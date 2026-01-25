from django.urls import path, include
from django.shortcuts import render
from store.models import Book

def home(request):
    books = Book.objects.all()[:8]
    return render(request, 'home.html', {'books': books})

urlpatterns = [
    path('', home, name='home'),
    path('books/', include('store.urls.book_urls')),
    path('', include('store.urls.customer_urls')),
    path('staff/', include('store.urls.staff_urls')),
    path('', include('store.urls.order_urls')),
]