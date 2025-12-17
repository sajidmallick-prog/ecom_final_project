from django.shortcuts import render, get_object_or_404, redirect
import razorpay
import time
import requests.exceptions
import logging
from django.http import JsonResponse
from decimal import Decimal

from ecommerce_final import settings
from orderapp.models import Order
from .models import Payment
from productapp.models import Product
from cartapp.models import Cart
from orderitemapp.models import OrderItem
from usersapp.decoraters import custom_login_required
from django.db.models import F
from django.db import transaction
from django.core.mail import EmailMessage
from django.conf import settings
import os
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.core.mail import send_mail
from django.views.decorators.csrf import csrf_exempt

# Initialize logger
logger = logging.getLogger(__name__)

# Razorpay client initialization
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

def payment(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, "paymentsapp/payment.html", {
        "order": order,
        "amount": order.total_price / 100
    })


def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'orderapp/order_success.html', {'order': order})

def send_order_confirmation_email(order, domain):
    subject = f"Order Confirmation - #{order.razorpay_order_id}"
    receipt_url = f"{domain}/order/receipt/{order.id}/"
    
    html_message = render_to_string('orderapp/emails/order_confirmation.html', {
        'order': order,
        'items': OrderItem.objects.filter(order=order),
        'user': order.user,
        'receipt_url': receipt_url
    })

    plain_message = strip_tags(html_message)

    send_mail(
        subject=subject,
        message=plain_message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[order.user.email],
        html_message=html_message,
        fail_silently=False
    )

@custom_login_required
def create_order(request):
    if request.method == 'POST':
        try:
            # Get order_id from POST data
            order_id = request.POST.get("order_id")
            if not order_id:
                logger.error("Missing order ID in request")
                return JsonResponse({
                    "status": "error",
                    "message": "Missing order ID"
                }, status=400)
                
            try:
                # Retrieve order with proper error handling
                order = Order.objects.get(id=order_id, user=request.user)
            except Order.DoesNotExist:
                logger.error(f"Order not found: {order_id} for user {request.user.id}")
                return JsonResponse({
                    "status": "error",
                    "message": "Order not found or you don't have permission"
                }, status=404)
                
            # Check if order is already paid
            if Payment.objects.filter(order=order, status='Completed').exists():
                logger.warning(f"Order already paid: {order_id}")
                return JsonResponse({
                    "status": "error",
                    "message": "Order has already been paid"
                }, status=400)

            # Calculate amount correctly (convert to paisa)
            amount_inr = order.total_price
            amount_paise = int(amount_inr * 100)  # Convert rupees to paisa
            
            if amount_paise <= 0:
                logger.error(f"Invalid amount for order {order_id}: {amount_inr}")
                return JsonResponse({
                    "status": "error",
                    "message": "Invalid order amount"
                }, status=400)

            # Create Razorpay order
            order_response = client.order.create({
                "amount": amount_paise,
                "currency": "INR",
                "payment_capture": 1
            })

            # Create or update payment record
            payment, created = Payment.objects.get_or_create(
                order=order,
                defaults={
                    'user': request.user,
                    'amount': amount_inr,
                    'payment_method': 'Razorpay',
                    'status': 'Pending',
                    'transaction_id': order_response['id']
                }
            )

            if not created:
                payment.transaction_id = order_response['id']
                payment.status = 'Pending'
                payment.save()

            # Update order with Razorpay ID
            order.razorpay_order_id = order_response['id']
            order.save()

            return JsonResponse({
                "status": "success",
                "key": settings.RAZORPAY_KEY_ID,
                "order_id": order_response['id'],
                "amount": amount_paise,
                "display_amount": "{:.2f}".format(float(amount_inr)),  # Human-readable rupees
                "currency": "INR",
                "name": "Pshop",
                "description": "Order Payment",
                "prefill": {
                    "name": request.user.get_full_name(),
                    "email": request.user.email
                },
                "order_id_db": order.id
            })
        except Exception as e:
            logger.error(f"Error in create_order: {str(e)}", exc_info=True)
            return JsonResponse({
                "status": "error",
                "message": "Payment processing failed"
            }, status=500)
    return JsonResponse({
        "status": "error",
        "message": "Invalid request method"
    }, status=405)

@custom_login_required
def verify_payment(request):
    if request.method == "POST":
        try:
            data = request.POST
            logger.debug(f"Received payment verification data: {data}")

            razorpay_order_id = data.get("razorpay_order_id")
            razorpay_payment_id = data.get("razorpay_payment_id")
            razorpay_signature = data.get("razorpay_signature")

            if not all([razorpay_order_id, razorpay_payment_id, razorpay_signature]):
                return JsonResponse({
                    "success": False,
                    "error": "Missing required payment details."
                }, status=400)

            # 1. Verify the Razorpay signature
            params_dict = {
                "razorpay_order_id": razorpay_order_id,
                "razorpay_payment_id": razorpay_payment_id,
                "razorpay_signature": razorpay_signature,
            }

            client.utility.verify_payment_signature(params_dict)
            logger.info("Payment verification successful")

            # 2. Mark payment and order as complete
            try:
                payment = Payment.objects.get(transaction_id=razorpay_order_id)
            except Payment.DoesNotExist:
                return JsonResponse({
                    "success": False,
                    "error": "Payment record not found"
                }, status=404)
                
            # Check if payment is already completed
            if payment.status == 'Completed':
                return JsonResponse({
                    "success": True,
                    "message": "Payment already processed",
                    "order_id": payment.order.id
                })

            order = payment.order
            
            # Process stock reduction
            with transaction.atomic():
                # Reduce stock from order items
                order_items = OrderItem.objects.filter(order=order)
                for item in order_items:
                    product = item.product
                    quantity = item.quantity
                    
                    if product.stock < quantity:
                        # Insufficient stock - cancel transaction
                        return JsonResponse({
                            "success": False,
                            "error": f"Insufficient stock for {product.product_name}"
                        }, status=400)
                        
                    # Update product stock
                    product.stock = F('stock') - quantity
                    product.save()
                
                # Update payment and order status
                payment.status = 'Completed'
                payment.is_paid = True
                payment.save()

                order.status = 'Completed'
                order.save()

            # Clear user's cart after successful payment
            Cart.objects.filter(user=request.user).delete()
            logger.info("Cleared user cart after successful payment")

            # Send confirmation email
            domain = request.build_absolute_uri('/')[:-1]
            send_order_confirmation_email(order, domain)
            logger.info("Order confirmation email sent")

            return JsonResponse({
                "success": True,
                "message": "Payment verified and items processed",
                "order_id": order.id
            })
    
        except razorpay.errors.SignatureVerificationError:
            logger.error("Payment signature verification failed")
            return JsonResponse({
                "success": False,
                "error": "Invalid payment signature"
            }, status=400)

        except Exception as e:
            logger.error(f"Payment verification error: {str(e)}", exc_info=True)
            return JsonResponse({
                "success": False,
                "error": "Internal server error"
            }, status=500)

    return JsonResponse({
        "success": False,
        "error": "Invalid request method"
    }, status=405)
