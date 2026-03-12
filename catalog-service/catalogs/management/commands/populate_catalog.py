from django.core.management.base import BaseCommand
from catalogs.models import Product


class Command(BaseCommand):
    help = 'Populate catalog with sample products'

    def handle(self, *args, **kwargs):
        products_data = [
            {
                "name": "Classic Literature Collection",
                "description": "A curated collection of timeless classics including Pride and Prejudice, 1984, and The Great Gatsby",
                "category": "book",
                "price": 99.99,
                "stock": 20,
                "image_url": "https://images.unsplash.com/photo-1457369804613-52c61a468e7d?w=400"
            },
            {
                "name": "Modern Fiction Bundle",
                "description": "Contemporary bestsellers including Where the Crawdads Sing and The Midnight Library",
                "category": "book",
                "price": 79.99,
                "stock": 25,
                "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400"
            },
            {
                "name": "Self-Help Essentials",
                "description": "Top self-improvement books including Atomic Habits and The Alchemist",
                "category": "book",
                "price": 89.99,
                "stock": 30,
                "image_url": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400"
            },
            {
                "name": "Fantasy Adventure Pack",
                "description": "Epic fantasy novels including The Lord of the Rings and The Hobbit",
                "category": "book",
                "price": 119.99,
                "stock": 15,
                "image_url": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400"
            },
            {
                "name": "Young Adult Favorites",
                "description": "Bestselling YA novels including Harry Potter series and The Catcher in the Rye",
                "category": "book",
                "price": 94.99,
                "stock": 35,
                "image_url": "https://images.unsplash.com/photo-1551029506-0807df4e2031?w=400"
            },
            {
                "name": "Mystery & Thriller Collection",
                "description": "Page-turning mysteries including The Da Vinci Code and more",
                "category": "book",
                "price": 74.99,
                "stock": 28,
                "image_url": "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=400"
            },
            {
                "name": "Non-Fiction Bestsellers",
                "description": "Award-winning non-fiction including Sapiens and Educated",
                "category": "book",
                "price": 84.99,
                "stock": 22,
                "image_url": "https://images.unsplash.com/photo-1519682337058-a94d519337bc?w=400"
            }
        ]

        created = 0
        for product_data in products_data:
            product, created_flag = Product.objects.get_or_create(
                name=product_data['name'],
                defaults=product_data
            )
            if created_flag:
                created += 1
                self.stdout.write(self.style.SUCCESS(f'✓ Created: {product.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'⊙ Already exists: {product.name}'))

        self.stdout.write(self.style.SUCCESS(f'\n✅ Created {created}/{len(products_data)} products'))
