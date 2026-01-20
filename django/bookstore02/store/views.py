from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q, Count
from .models import *

# Book Views
def book_list(request):
    query = request.GET.get('q', '')
    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) | Q(author__icontains=query)
        )
    else:
        books = Book.objects.all()
    
    return render(request, 'book/list.html', {'books': books, 'query': query})

def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    ratings = Rating.objects.filter(book=book)
    avg_rating = sum(r.score for r in ratings) / len(ratings) if ratings else 0
    
    # Recommendation
    recommended_books = recommend_books(book_id)
    
    return render(request, 'book/detail.html', {
        'book': book,
        'ratings': ratings,
        'avg_rating': avg_rating,
        'recommended_books': recommended_books
    })

def recommend_books(book_id):
    """Customers who bought this also bought..."""
    related = CartItem.objects.filter(book_id=book_id)
    carts = [c.cart_id for c in related]
    items = CartItem.objects.filter(cart_id__in=carts)
    books = Book.objects.filter(id__in=[i.book_id for i in items])
    return books.exclude(id=book_id).distinct()[:4]

# Staff Views
def staff_dashboard(request):
    return render(request, 'staff/dashboard.html')

def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        stock_quantity = request.POST.get('stock_quantity')
        description = request.POST.get('description', '')
        
        Book.objects.create(
            title=title,
            author=author,
            price=price,
            stock_quantity=stock_quantity,
            description=description
        )
        messages.success(request, 'Thêm sách thành công!')
        return redirect('book_list')
    
    return render(request, 'staff/add_book.html')

def update_stock(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 0))
        book.stock_quantity += quantity
        book.save()
        messages.success(request, f'Đã cập nhật tồn kho cho "{book.title}"')
        return redirect('book_list')
    
    return render(request, 'staff/update_stock.html', {'book': book})

# Cart Views
def view_cart(request):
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
    customer_id = request.session.get('customer_id')
    if not customer_id:
        messages.warning(request, 'Vui lòng đăng nhập để thêm vào giỏ hàng')
        return redirect('customer_login')
    
    customer = get_object_or_404(Customer, id=customer_id)
    book = get_object_or_404(Book, id=book_id)
    
    # Get or create active cart
    cart, created = Cart.objects.get_or_create(customer=customer, is_active=True)
    
    # Check if book already in cart
    cart_item = CartItem.objects.filter(cart=cart, book=book).first()
    
    if cart_item:
        cart_item.quantity += 1
        cart_item.save()
    else:
        CartItem.objects.create(cart=cart, book=book, quantity=1)
    
    messages.success(request, f'Đã thêm "{book.title}" vào giỏ hàng')
    return redirect('book_detail', book_id=book_id)

def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    messages.success(request, 'Đã xóa sản phẩm khỏi giỏ hàng')
    return redirect('view_cart')

def update_cart_item(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(CartItem, id=item_id)
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity > 0:
            item.quantity = quantity
            item.save()
        else:
            item.delete()
        
    return redirect('view_cart')

# Order Views
def checkout(request):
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
        
        # Create payment
        payment = Payment.objects.create(
            method_name=payment_method,
            status='pending'
        )
        
        # Calculate total
        total = cart.get_total() + shipping.fee
        
        # Create order
        order = Order.objects.create(
            customer=customer,
            total_price=total,
            payment=payment,
            shipping=shipping,
            shipping_address=shipping_address,
            status='pending'
        )
        
        # Create order items
        for cart_item in cart.cartitem_set.all():
            OrderItem.objects.create(
                order=order,
                book=cart_item.book,
                quantity=cart_item.quantity,
                price=cart_item.book.price
            )
            
            # Update stock
            book = cart_item.book
            book.stock_quantity -= cart_item.quantity
            book.save()
        
        # Deactivate cart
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
    order = get_object_or_404(Order, id=order_id)
    order_items = OrderItem.objects.filter(order=order)
    
    return render(request, 'order/detail.html', {
        'order': order,
        'order_items': order_items
    })

def order_history(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('customer_login')
    
    orders = Order.objects.filter(customer_id=customer_id)
    return render(request, 'order/history.html', {'orders': orders})

# Customer Views
def customer_register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone', '')
        address = request.POST.get('address', '')
        
        if Customer.objects.filter(email=email).exists():
            messages.error(request, 'Email đã tồn tại')
        else:
            customer = Customer.objects.create(
                name=name,
                email=email,
                password=password,
                phone=phone,
                address=address
            )
            messages.success(request, 'Đăng ký thành công!')
            return redirect('customer_login')
    
    return render(request, 'customer/register.html')

def customer_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            customer = Customer.objects.get(email=email, password=password)
            request.session['customer_id'] = customer.id
            messages.success(request, f'Xin chào, {customer.name}!')
            return redirect('book_list')
        except Customer.DoesNotExist:
            messages.error(request, 'Email hoặc mật khẩu không đúng')
    
    return render(request, 'customer/login.html')

def customer_logout(request):
    request.session.flush()
    messages.success(request, 'Đã đăng xuất')
    return redirect('book_list')

def home(request):
    books = Book.objects.all()[:8]
    return render(request, 'home.html', {'books': books})