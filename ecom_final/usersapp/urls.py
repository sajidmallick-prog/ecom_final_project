from django.urls import path
from .views import (RegisterAPIView, LoginAPIView, UserAPIView, RefreshAPIView, LogoutAPIView, 
customer_registration, activate, admin_registration, customer_login, myAccount, logout,  order_list)

urlpatterns = [
    path('register/', customer_registration, name='customer_registration'),
    path('customer_login/', customer_login, name='customer_login'),
    path('myAccount/', myAccount, name='myAccount'),
    path('logout/', logout, name='logout'),
    path('activate/<uidb64>/<token>/', activate, name='activate'),
    path('admin_registration/', admin_registration, name='admin_registration'),
    path('order_list/', order_list, name='order_list'),  # New URL pattern for order list

    # path('api/register/', RegisterAPIView.as_view()),
    # path('login/', LoginAPIView.as_view()),
    # path('user/', UserAPIView.as_view()),
    # path('refresh/', RefreshAPIView.as_view(), name="api_register"),
    # path('logout/', LogoutAPIView.as_view()),

    # API views
    path('api/register/', RegisterAPIView.as_view(), name='api_register'),
    path('api/login/', LoginAPIView.as_view(), name='api_login'),
    path('api/user/', UserAPIView.as_view(), name='api_user'),
    path('api/refresh/', RefreshAPIView.as_view(), name='api_refresh'),
    path('api/logout/', LogoutAPIView.as_view(), name='api_logout'),

    # path('signup/', signup, name='signup'),
    # path('logout/', api_logout, name='logout'),
]
