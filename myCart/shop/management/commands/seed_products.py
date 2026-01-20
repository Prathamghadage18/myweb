from datetime import date
from django.core.management.base import BaseCommand
from shop.models import Product


class Command(BaseCommand):
    help = "Seed the database with Home category products (around 4 items)."

    def handle(self, *args, **options):
        products_data = [
            {
                "product_name": "Wall Clock",
                "category": "Home",
                "subcategory": "Decor",
                "desc": "Modern wall clock with silent movement and minimalist design.",
                "pub_date": date.today(),
                "image": "shop/images/wall.jpg",
            },
            {
                "product_name": "Table Organizer",
                "category": "Home",
                "subcategory": "Office",
                "desc": "Multi-compartment desk organizer for stationery and accessories.",
                "pub_date": date.today(),
                "image": "shop/images/table.jpg",
            },
            {
                "product_name": "LED String Lights",
                "category": "Home",
                "subcategory": "Decor",
                "desc": "Warm white LED string lights for cozy room decoration.",
                "pub_date": date.today(),
                "image": "shop/images/led.jpg",
            },
        ]

        created = 0
        updated = 0

        for product_data in products_data:
            defaults = product_data.copy()
            product_name = defaults.pop("product_name")

            obj, was_created = Product.objects.update_or_create(
                product_name=product_name,
                defaults=defaults,
            )

            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Home products seeded successfully (created: {created}, updated: {updated})."
            )
        )