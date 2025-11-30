from django.urls import path
from . import views

urlpatterns = [
    path('cart/', views.view_cart, name='view_cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),

    path('profile/', views.profile_view, name='profile_view'),
    path('profile/update/', views.profile_update, name='profile_update'),

    path('orders/', views.order_history, name='order_history'),

    path('admin/orders/', views.manage_orders, name='manage_orders'),
    path('admin/orders/update/<int:order_id>/', views.update_order_status, name='update_order_status'),

    path('products/create/', views.product_create, name='product_create'),

    path('', views.home, name='home'), 
]