from django.core.management.base import BaseCommand
from customers.models import Customer


class Command(BaseCommand):
    help = 'Populate customer database with sample data'

    def handle(self, *args, **kwargs):
        customers_data = [
            {
                "name": "John Doe",
                "email": "john.doe@example.com",
                "phone": "+1-555-0101",
                "address": "123 Main St, New York, NY 10001"
            },
            {
                "name": "Jane Smith",
                "email": "jane.smith@example.com",
                "phone": "+1-555-0102",
                "address": "456 Oak Ave, Los Angeles, CA 90001"
            },
            {
                "name": "Bob Johnson",
                "email": "bob.johnson@example.com",
                "phone": "+1-555-0103",
                "address": "789 Pine Rd, Chicago, IL 60601"
            },
            {
                "name": "Alice Williams",
                "email": "alice.williams@example.com",
                "phone": "+1-555-0104",
                "address": "321 Elm St, Houston, TX 77001"
            },
            {
                "name": "Charlie Brown",
                "email": "charlie.brown@example.com",
                "phone": "+1-555-0105",
                "address": "654 Maple Dr, Phoenix, AZ 85001"
            },
            {
                "name": "Diana Prince",
                "email": "diana.prince@example.com",
                "phone": "+1-555-0106",
                "address": "987 Cedar Ln, Philadelphia, PA 19101"
            },
            {
                "name": "Edward Norton",
                "email": "edward.norton@example.com",
                "phone": "+1-555-0107",
                "address": "147 Birch Blvd, San Antonio, TX 78201"
            },
            {
                "name": "Fiona Green",
                "email": "fiona.green@example.com",
                "phone": "+1-555-0108",
                "address": "258 Walnut Way, San Diego, CA 92101"
            },
            {
                "name": "George Harris",
                "email": "george.harris@example.com",
                "phone": "+1-555-0109",
                "address": "369 Spruce St, Dallas, TX 75201"
            },
            {
                "name": "Helen Park",
                "email": "helen.park@example.com",
                "phone": "+1-555-0110",
                "address": "741 Ash Ave, San Jose, CA 95101"
            }
        ]

        created = 0
        for customer_data in customers_data:
            customer, created_flag = Customer.objects.get_or_create(
                email=customer_data['email'],
                defaults=customer_data
            )
            if created_flag:
                created += 1
                self.stdout.write(self.style.SUCCESS(f'✓ Created: {customer.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'⊙ Already exists: {customer.name}'))

        self.stdout.write(self.style.SUCCESS(f'\n✅ Created {created}/{len(customers_data)} customers'))
