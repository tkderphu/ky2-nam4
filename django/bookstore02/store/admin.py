from django.contrib import admin
from .models import *

admin.site.register(Book)
admin.site.register(Customer)
admin.site.register(Staff)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Payment)
admin.site.register(Shipping)
admin.site.register(Rating)