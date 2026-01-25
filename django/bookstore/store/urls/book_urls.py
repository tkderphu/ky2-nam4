from django.urls import path
from store.controllers.bookController import book_list, book_detail

urlpatterns = [
    path('', book_list, name='book_list'),
    path('<int:book_id>/', book_detail, name='book_detail'),
]
