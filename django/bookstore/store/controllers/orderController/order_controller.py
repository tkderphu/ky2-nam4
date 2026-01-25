from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from store.models import Customer, Cart, Order, OrderItem, Payment, Shipping

def checkout(request):
    """Thanh toán đơn hàng"""
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('customer_login')
    
    customer = get_object_or_404(Customer, id=customer_id)
    cart = Cart.objects.filter(customer=customer, is_active=True).first()
    
    if not cart or not cart.cartitem_set.exists():
        messages.warning(request, 'Giỏ hàng trống')
        return redirect('view_cart')
    
    shipping_methods = Shipping.objects.all()
    
    if request.method == 'POST':
        shipping_id = request.POST.get('shipping')
        payment_method = request.POST.get('payment')
        shipping_address = request.POST.get('address')
        
        shipping = get_object_or_404(Shipping, id=shipping_id)
        
        # Tạo payment
        payment = Payment.objects.create(
            method_name=payment_method,
            status='pending'
        )
        
        # Tính tổng tiền
        total = cart.get_total() + shipping.fee
        
        # Tạo order
        order = Order.objects.create(
            customer=customer,
            total_price=total,
            payment=payment,
            shipping=shipping,
            shipping_address=shipping_address,
            status='pending'
        )
        
        # Tạo order items
        for cart_item in cart.cartitem_set.all():
            OrderItem.objects.create(
                order=order,
                book=cart_item.book,
                quantity=cart_item.quantity,
                price=cart_item.book.price
            )
            
            # Cập nhật tồn kho
            book = cart_item.book
            book.stock_quantity -= cart_item.quantity
            book.save()
        
        # Đánh dấu giỏ hàng không active
        cart.is_active = False
        cart.save()
        
        messages.success(request, f'Đặt hàng thành công! Mã đơn hàng: {order.id}')
        return redirect('order_detail', order_id=order.id)
    
    return render(request, 'cart/checkout.html', {
        'cart': cart,
        'shipping_methods': shipping_methods,
        'customer': customer
    })


def order_detail(request, order_id):
    """Xem chi tiết đơn hàng"""
    order = get_object_or_404(Order, id=order_id)
    order_items = OrderItem.objects.filter(order=order)
    
    return render(request, 'order/detail.html', {
        'order': order,
        'order_items': order_items
    })


def order_history(request):
    """Xem lịch sử đơn hàng"""
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('customer_login')
    
    orders = Order.objects.filter(customer_id=customer_id)
    return render(request, 'order/history.html', {'orders': orders})