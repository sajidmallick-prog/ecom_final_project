from django.urls import path
from .views import OrderListCreateView, OrderDetailView, order_form, order_list, download_order_pdf, payment,order_form_cart, order_receipt, complete_order,add_delivery_address, debug_urls


urlpatterns = [
    path('delivery-address/<int:order_id>/', add_delivery_address, name='add_delivery_address'),
    path('complete-order/<int:order_id>/', complete_order, name='complete_order'),
    path('payment/<int:order_id>/', payment, name='payment'),
    path('order_form/<int:product_id>/<int:category_id>/', order_form, name='order_form'),
    path('order_pdf/<int:order_id>/', download_order_pdf, name='download_order_pdf'),
    path('order_list/', order_list, name='order_list'), 
    path('order_form_cart/', order_form_cart, name='order_form_cart'),
    path('receipt/<int:order_id>/', order_receipt, name='order_receipt'),
    path('debug-urls/', debug_urls),


    path('orders/', OrderListCreateView.as_view(), name='order-list-create'),
    path('orders/<int:pk>/', OrderDetailView.as_view(), name='order-detail'),
]