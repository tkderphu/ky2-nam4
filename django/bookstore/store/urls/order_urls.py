from django.urls import path
from store.controllers.orderController import (
    view_cart, add_to_cart, remove_from_cart, update_cart_item,
    checkout, order_detail, order_history
)

urlpatterns = [
    # Cart
    path('cart/', view_cart, name='view_cart'),
    path('cart/add/<int:book_id>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:item_id>/', update_cart_item, name='update_cart_item'),
    
    # Checkout
    path('checkout/', checkout, name='checkout'),
    
    # Orders
    path('orders/', order_history, name='order_history'),
    path('orders/<int:order_id>/', order_detail, name='order_detail'),
]
