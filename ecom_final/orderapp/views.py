from django.shortcuts import render, get_object_or_404, redirect, reverse
from django.contrib.auth.decorators import login_required
from productapp.models import Product, Category
from .models import Order
from usersapp.decoraters import custom_login_required
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from orderitemapp.models import OrderItem
from cartapp.models import Cart
from django.views.decorators.csrf import csrf_protect
from .models import DeliveryAddress
from django.conf import settings
import logging
from django.core.paginator import Paginator
from django.db import transaction
from decimal import Decimal
from django.contrib import messages


logger = logging.getLogger(__name__)


def debug_urls(request):
    urls = [
        reverse('add_delivery_address', kwargs={'order_id': 1}),
        reverse('complete_order', kwargs={'order_id': 1}),
        reverse('payment', kwargs={'order_id': 1})
    ]
    return HttpResponse("<br>".join(urls))


# Address Collection View
# @custom_login_required
# def add_delivery_address(request, order_id):
#     # Handle new orders
#     if order_id == 'new':
#         # Create temporary order
#         order = Order.objects.create(
#             user=request.user,
#             status='incomplete',
#             total_price=0
#         )
#         return redirect('add_delivery_address', order_id=order.id)
    
#     order = get_object_or_404(Order, id=order_id, user=request.user, status='incomplete')
    
#     if request.method == 'POST':
#         # # Create and associate address
#         # delivery_address = DeliveryAddress.objects.create(
#         #     user=request.user,
#         #     full_name=request.POST.get('full_name'),
#         #     phone=request.POST.get('phone'),
#         #     address=request.POST.get('address'),
#         #     city=request.POST.get('city'),
#         #     state=request.POST.get('state'),
#         #     postal_code=request.POST.get('postal_code'),
#         #     country=request.POST.get('country')
#         # )
#         if request.method == 'POST':
#             full_name = request.POST.get('full_name', '').strip()
#             country_code = request.POST.get('country_code', '').strip()
#             phone = request.POST.get('phone', '').strip()
#             address = request.POST.get('address', '').strip()
#             city = request.POST.get('city', '').strip()
#             state = request.POST.get('state', '').strip()
#             postal_code = request.POST.get('postal_code', '').strip()
#             country = request.POST.get('country', '').strip()
#          # Manual validation
#         errors = []
#         if not full_name.replace(' ', '').isalpha():
#             errors.append("Full name should contain only letters and spaces.")
#         if not country_code.startswith('+') or not country_code[1:].isdigit():
#              errors.append("Country code must start with '+' followed by digits.")
       

#         if not phone.isdigit() or len(phone) != 10:
#             errors.append("Phone number must be a 10-digit numeric value.")
#         if not address:
#             errors.append("Address is required.")
#         if not city.replace(' ', '').isalpha():
#             errors.append("City should contain only letters.")
#         if not state.replace(' ', '').isalpha():
#             errors.append("State should contain only letters.")
#         if not postal_code.isdigit() or len(postal_code) != 6:
#             errors.append("Postal code must be a 6-digit number.")
#         if not country.replace(' ', '').isalpha():
#             errors.append("Country should contain only letters.")

#         # If any errors, re-render form with messages
#         if errors:
#             for error in errors:
#                 messages.error(request, error)
#             return render(request, 'orderapp/delivery_address.html', {
#                 'order': order,
#                 'form_data': request.POST
#             })
        
#         full_phone = f"{country_code} {phone}"
#         # Save delivery address
#         delivery_address = DeliveryAddress.objects.create(
#             user=request.user,
#             full_name=full_name,
#             phone=phone,
#             address=address,
#             city=city,
#             state=state,
#             postal_code=postal_code,
#             country=country
#         )




#         order.delivery_address = delivery_address
#         order.status = 'pending'
#         order.save()
        
#         # Redirect to complete order creation
#         return redirect('complete_order', order_id=order.id)

#     return render(request, 'orderapp/delivery_address.html', {'order': order})

@custom_login_required
def add_delivery_address(request, order_id):
    if order_id == 'new':
        # Create temporary order
        order = Order.objects.create(
            user=request.user,
            status='incomplete',
            total_price=0
        )
        return redirect('add_delivery_address', order_id=order.id)

    order = get_object_or_404(Order, id=order_id, user=request.user, status='incomplete')

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        country_code = request.POST.get('country_code', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        city = request.POST.get('city', '').strip()
        state = request.POST.get('state', '').strip()
        postal_code = request.POST.get('postal_code', '').strip()
        country = request.POST.get('country', '').strip()

        # Manual validation
        errors = []
        if not full_name.replace(' ', '').isalpha():
            errors.append("Full name should contain only letters and spaces.")
        if not country_code.startswith('+') or not country_code[1:].isdigit():
            errors.append("Country code must start with '+' followed by digits.")
        if not phone.isdigit() or len(phone) != 10:
            errors.append("Phone number must be a 10-digit numeric value.")
        if not address:
            errors.append("Address is required.")
        if not city.replace(' ', '').isalpha():
            errors.append("City should contain only letters.")
        if not state.replace(' ', '').isalpha():
            errors.append("State should contain only letters.")
        if not postal_code.isdigit() or len(postal_code) != 6:
            errors.append("Postal code must be a 6-digit number.")
        if not country.replace(' ', '').isalpha():
            errors.append("Country should contain only letters.")

        # If any errors, re-render form with messages
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'orderapp/delivery_address.html', {
                'order': order,
                'form_data': request.POST
            })

        # Save delivery address
        delivery_address = DeliveryAddress.objects.create(
            user=request.user,
            full_name=full_name,
            phone=phone,
            address=address,
            city=city,
            state=state,
            postal_code=postal_code,
            country=country
        )

        order.delivery_address = delivery_address
        order.status = 'pending'
        order.save()

        return redirect('complete_order', order_id=order.id)

    return render(request, 'orderapp/delivery_address.html', {'order': order})



@custom_login_required
def payment(request, order_id):  # Add this view
    order = get_object_or_404(Order, id=order_id, user=request.user)
    amount_in_paise = int(order.total_price)
    
    return render(request, "paymentsapp/payment.html", {
        "order": order,
        "amount": amount_in_paise,
        "key": settings.RAZORPAY_KEY_ID,
        "name": "Your Store Name",
        "description": f"Payment for Order #{order.id}",
        "prefill": {
            "name": request.user.get_full_name(),
            "email": request.user.email,
            "contact": request.user.phone
        }
    })


# Single Product Order
@custom_login_required
def order_form(request, product_id, category_id):
    try:
        product = get_object_or_404(Product, id=product_id, category_id=category_id)
        
        if request.method == "POST":
            quantity = int(request.POST.get("quantity", 1))
            
            if product.stock < quantity:
                return JsonResponse({
                    "message": f"Not enough stock for {product.product_name}"
                }, status=400)
            
            # Create minimal order
            order = Order.objects.create(
                user=request.user,
                status='incomplete',
                total_price=0
            )
            
            # Store product info in session
            request.session[f'order_{order.id}'] = {
                'type': 'product',
                'product_id': product.id,
                'quantity': quantity
            }
            request.session.modified = True
            
            return JsonResponse({
                'redirect_url': reverse('add_delivery_address', args=[order.id])
            })
        
        # GET handling
        quantity_range = range(1, product.stock + 1) if product.stock > 0 else range(1)
        context = {'product': product, 'quantity_range': quantity_range}
        return render(request, 'orderapp/add_order.html', context)
    
    except Exception as e:
        import traceback
        traceback.print_exc()  # Log error to console
        return JsonResponse({
            "message": f"Server error: {str(e)}"
        }, status=500)

from decimal import Decimal

@custom_login_required
def order_form_cart(request):
    cart_items = Cart.objects.filter(user=request.user, is_active=True).select_related('product')
    total_price = Decimal('70.00')

    for item in cart_items:
        total_price += item.product.price * item.quantity

    if request.method == "POST":
        try:
            with transaction.atomic():
                order = Order.objects.create(
                    user=request.user,
                    status='incomplete',
                    total_price=0
                )

                request.session[f'order_{order.id}'] = {
                    'type': 'cart'
                }
                request.session.modified = True  # ✅ ✅ ✅ VERY IMPORTANT!

                return JsonResponse({
                    "status": "success",
                    "redirect_url": f"/order/delivery-address/{order.id}/"
                })

        except Exception as e:
            return JsonResponse({
                "status": "error",
                "message": str(e)
            }, status=400)

    return render(request, 'orderapp/add_order.html', {
        'cart_items': cart_items,
        'total_price': total_price,
        'item_count': cart_items.count()
    })


# Order Completion View
@custom_login_required
def complete_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user, status='pending')

    # ✅ Debug print here
    print("session keys:", request.session.keys())
    print("session data for this order:", request.session.get(f'order_{order.id}'))

    # Get order data from session
    order_data = request.session.get(f'order_{order.id}')
    if not order_data:
        return HttpResponse("⚠️ Order data not found in session. Session keys: " + str(request.session.keys()))

    
    # Get order data from session
    order_data = request.session.get(f'order_{order.id}')
    if not order_data:
        return JsonResponse({'error': 'Order data not found'}, status=400)
    
    if order_data['type'] == 'product':
        # Handle single product order
        product = Product.objects.get(id=order_data['product_id'])
        quantity = order_data['quantity']
        
        # Validate stock
        if product.stock < quantity:
            order.status = 'cancelled'
            order.save()
            return JsonResponse({
                'error': f'Not enough stock for {product.product_name}'
            }, status=400)
        
        # Create order item
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=quantity,
            price_at_purchase=product.price
        )
        
        # Update total price
        order.total_price = product.price * quantity + 70
        order.save()
        
    else:  # Cart order
        cart_items = Cart.objects.filter(user=request.user, is_active=True)
        total_price = 0
        
        # Create order items
        for item in cart_items:
            # Validate stock
            if item.product.stock < item.quantity:
                order.status = 'cancelled'
                order.save()
                return JsonResponse({
                    'error': f'Not enough stock for {item.product.product_name}'
                }, status=400)
            
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price_at_purchase=item.product.price
            )
            total_price += item.product.price * item.quantity
            
            # # Update stock
            # item.product.stock -= item.quantity
            # item.product.save()
        
        # Update order total
        order.total_price = total_price + 70
        order.save()
        
        # Clear cart
        cart_items.update(is_active=False)
    
    # Clean up session data
    if f'order_{order.id}' in request.session:
        del request.session[f'order_{order.id}']
        request.session.modified = True
    
    # Redirect to payment
    return redirect('payment', order_id=order.id)

@custom_login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orderapp/order_list.html', {'orders': orders})    

@custom_login_required
def download_order_pdf(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    items = OrderItem.objects.filter(order=order)
    for item in items:
        item.total_price = item.quantity * item.price_at_purchase

    
    template_path = 'orderapp/order_pdf.html'
    context = {'order': order, 'items': items}

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="order_{order_id}.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF: <pre>' + html + '</pre>')
    return response 

@custom_login_required
def order_receipt(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    items = OrderItem.objects.filter(order=order)

    return render(request, 'orderapp/order_receipt.html', {
        'order': order,
        'items': items
    })





from rest_framework import generics
from .models import Order
from .serializers import OrderSerializer

# List and Create Orders
class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

# Retrieve, Update, and Delete Order
class OrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

