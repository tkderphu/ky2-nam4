from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from store.models import Book, Rating, CartItem

def book_list(request):
    """Hiển thị danh sách sách"""
    query = request.GET.get('q', '')
    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) | Q(author__icontains=query)
        )
    else:
        books = Book.objects.all()
    
    return render(request, 'book/list.html', {'books': books, 'query': query})


def book_detail(request, book_id):
    """Hiển thị chi tiết sách"""
    book = get_object_or_404(Book, id=book_id)
    ratings = Rating.objects.filter(book=book)
    avg_rating = sum(r.score for r in ratings) / len(ratings) if ratings else 0
    
    # Gợi ý sách
    recommended_books = recommend_books(book_id)
    
    return render(request, 'book/detail.html', {
        'book': book,
        'ratings': ratings,
        'avg_rating': avg_rating,
        'recommended_books': recommended_books
    })


def recommend_books(book_id):
    """
    Hàm gợi ý sách dựa trên lịch sử mua
    Nguyên lý: Customers who bought this also bought...
    """
    related = CartItem.objects.filter(book_id=book_id)
    carts = [c.cart_id for c in related]
    items = CartItem.objects.filter(cart_id__in=carts)
    books = Book.objects.filter(id__in=[i.book_id for i in items])
    return books.exclude(id=book_id).distinct()[:4]