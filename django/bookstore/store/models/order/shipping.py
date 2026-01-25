from django.db import models

class Shipping(models.Model):
    SHIPPING_METHODS = [
        ('standard', 'Standard Shipping'),
        ('express', 'Express Shipping'),
        ('same_day', 'Same Day Delivery'),
    ]
    
    method_name = models.CharField(max_length=50, choices=SHIPPING_METHODS)
    fee = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"{self.method_name} - {self.fee} VND"
    
    class Meta:
        db_table = 'shipping'