from django.contrib import admin
from .models import DeliveryAddress, Order

@admin.register(DeliveryAddress)
class DeliveryAddressAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'phone', 'city', 'state', 'postal_code', 'country', 'created_at')
    search_fields = ('full_name', 'phone', 'address', 'city', 'state', 'postal_code')
    list_filter = ('city', 'state', 'country')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'delivery_address', 'total_price', 'status', 'created_at', 'razorpay_order_id')
    search_fields = ('user__username', 'razorpay_order_id')
    list_filter = ('status', 'created_at')
