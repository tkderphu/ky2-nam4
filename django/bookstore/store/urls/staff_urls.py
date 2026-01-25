from django.urls import path
from store.controllers.staffController import staff_dashboard, add_book, update_stock

urlpatterns = [
    path('', staff_dashboard, name='staff_dashboard'),
    path('books/add/', add_book, name='add_book'),
    path('books/<int:book_id>/stock/', update_stock, name='update_stock'),
]
