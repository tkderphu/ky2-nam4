from django.db import models
from ..customer.customer import Customer
from .book import Book

class Rating(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    score = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.customer.name} - {self.book.title} - {self.score}"
    
    class Meta:
        db_table = 'rating'
        unique_together = ['customer', 'book']