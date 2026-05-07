from django.urls import path
from . import views

urlpatterns = [
    path('api/cart/', views.get_cart, name='get_cart'),
    path('api/cart/update/', views.update_cart, name='update_cart'),
    path('api/order/place/', views.place_order, name='place_order'),
    path('api/orders/', views.get_orders, name='get_orders'),
]
