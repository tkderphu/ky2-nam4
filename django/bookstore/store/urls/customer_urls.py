from django.urls import path
from store.controllers.customerController import customer_register, customer_login, customer_logout

urlpatterns = [
    path('register/', customer_register, name='customer_register'),
    path('login/', customer_login, name='customer_login'),
    path('logout/', customer_logout, name='customer_logout'),
]