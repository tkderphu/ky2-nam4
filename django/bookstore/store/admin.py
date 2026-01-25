from django.contrib import admin
from store.models import (
    Book, Rating, Customer, Staff,
    Cart, CartItem, Payment, Shipping, Order, OrderItem
)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'price', 'stock_quantity', 'created_at']
    search_fields = ['title', 'author']
    list_filter = ['created_at']


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'created_at']
    search_fields = ['name', 'email']


@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'email', 'created_at']
    list_filter = ['role']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'total_price', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['customer__name']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'is_active', 'created_at']
    list_filter = ['is_active']


admin.site.register(Rating)
admin.site.register(CartItem)
admin.site.register(Payment)
admin.site.register(Shipping)
admin.site.register(OrderItem)