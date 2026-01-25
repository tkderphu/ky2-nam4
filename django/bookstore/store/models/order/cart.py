from django.db import models
from ..customer.customer import Customer
from ..book.book import Book

class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Cart {self.id} - {self.customer.name}"
    
    def get_total(self):
        total = sum(item.get_subtotal() for item in self.cartitem_set.all())
        return total
    
    class Meta:
        db_table = 'cart'


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.book.title} x {self.quantity}"
    
    def get_subtotal(self):
        return self.book.price * self.quantity
    
    class Meta:
        db_table = 'cart_item'
