from django.core.management.base import BaseCommand
from store.models import Book, Shipping

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        # Books
        books = [
            {'title': 'Clean Code', 'author': 'Robert C. Martin', 'price': 350000, 'stock_quantity': 50, 'description': 'A Handbook of Agile Software Craftsmanship'},
            {'title': 'The Pragmatic Programmer', 'author': 'Andy Hunt', 'price': 420000, 'stock_quantity': 30, 'description': 'Your Journey To Mastery'},
            {'title': 'Design Patterns', 'author': 'Gang of Four', 'price': 480000, 'stock_quantity': 25, 'description': 'Elements of Reusable OO Software'},
            {'title': 'Refactoring', 'author': 'Martin Fowler', 'price': 390000, 'stock_quantity': 40, 'description': 'Improving Design of Existing Code'},
        ]
        
        for b in books:
            Book.objects.create(**b)
        
        # Shipping
        Shipping.objects.create(method_name='standard', fee=30000)
        Shipping.objects.create(method_name='express', fee=50000)
        Shipping.objects.create(method_name='same_day', fee=80000)
        
        self.stdout.write(self.style.SUCCESS('✓ Data seeded!'))