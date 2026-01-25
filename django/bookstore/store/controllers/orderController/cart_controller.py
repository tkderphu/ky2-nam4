from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from store.models import Customer, Book, Cart, CartItem

def view_cart(request):
    """Xem giỏ hàng"""
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('customer_login')
    
    cart = Cart.objects.filter(customer_id=customer_id, is_active=True).first()
    cart_items = CartItem.objects.filter(cart=cart) if cart else []
    total = cart.get_total() if cart else 0
    
    return render(request, 'cart/view.html', {
        'cart': cart,
        'cart_items': cart_items,
        'total': total
    })


def add_to_cart(request, book_id):
    """Thêm sách vào giỏ hàng"""
    customer_id = request.session.get('customer_id')
    if not customer_id:
        messages.warning(request, 'Vui lòng đăng nhập để thêm vào giỏ hàng')
        return redirect('customer_login')
    
    customer = get_object_or_404(Customer, id=customer_id)
    book = get_object_or_404(Book, id=book_id)
    
    # Lấy hoặc tạo giỏ hàng đang active
    cart, created = Cart.objects.get_or_create(customer=customer, is_active=True)
    
    # Kiểm tra sách đã có trong giỏ chưa
    cart_item = CartItem.objects.filter(cart=cart, book=book).first()
    
    if cart_item:
        cart_item.quantity += 1
        cart_item.save()
    else:
        CartItem.objects.create(cart=cart, book=book, quantity=1)
    
    messages.success(request, f'Đã thêm "{book.title}" vào giỏ hàng')
    return redirect('book_detail', book_id=book_id)


def remove_from_cart(request, item_id):
    """Xóa sản phẩm khỏi giỏ hàng"""
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    messages.success(request, 'Đã xóa sản phẩm khỏi giỏ hàng')
    return redirect('view_cart')


def update_cart_item(request, item_id):
    """Cập nhật số lượng sản phẩm trong giỏ"""
    if request.method == 'POST':
        item = get_object_or_404(CartItem, id=item_id)
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity > 0:
            item.quantity = quantity
            item.save()
        else:
            item.delete()
        
    return redirect('view_cart')