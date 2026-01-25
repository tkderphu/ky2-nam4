from django.shortcuts import render, redirect
from django.contrib import messages
from store.models import Customer

def customer_register(request):
    """Đăng ký tài khoản khách hàng"""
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
    """Đăng nhập khách hàng"""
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
    """Đăng xuất khách hàng"""
    request.session.flush()
    messages.success(request, 'Đã đăng xuất')
    return redirect('book_list')

