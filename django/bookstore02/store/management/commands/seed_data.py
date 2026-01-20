from django.core.management.base import BaseCommand
from store.models import Book, Shipping

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        # Create books
        Book.objects.create(
            title="Clean Code",
            author="Robert C. Martin",
            price=350000,
            stock_quantity=50,
            description="A Handbook of Agile Software Craftsmanship"
        )
        
        Book.objects.create(
            title="The Pragmatic Programmer",
            author="Andy Hunt",
            price=420000,
            stock_quantity=30,
            description="Your Journey To Mastery"
        )
        
        # Create shipping methods
        Shipping.objects.create(method_name="standard", fee=30000)
        Shipping.objects.create(method_name="express", fee=50000)
        Shipping.objects.create(method_name="same_day", fee=80000)
        
        self.stdout.write(self.style.SUCCESS('Data seeded successfully!'))