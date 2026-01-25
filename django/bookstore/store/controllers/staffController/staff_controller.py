from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from store.models import Book

def staff_dashboard(request):
    """Dashboard cho nhân viên"""
    return render(request, 'staff/dashboard.html')


def add_book(request):
    """Thêm sách mới vào kho"""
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
    """Cập nhật tồn kho sách"""
    book = get_object_or_404(Book, id=book_id)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 0))
        book.stock_quantity += quantity
        book.save()
        messages.success(request, f'Đã cập nhật tồn kho cho "{book.title}"')
        return redirect('book_list')
    
    return render(request, 'staff/update_stock.html', {'book': book})