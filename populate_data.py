#!/usr/bin/env python3
"""
Script to populate sample data into all microservices
Run this script after all services are up and running
"""

import requests
import json

# Service URLs
BOOK_SERVICE = "http://localhost:8002"
CATALOG_SERVICE = "http://localhost:8006"
CUSTOMER_SERVICE = "http://localhost:8001"

# Sample book data with images
books_data = [
    {
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "isbn": "978-0743273565",
        "price": "15.99",
        "stock": 50,
        "image_url": "https://images.unsplash.com/photo-1543002588-bfa74002ed7e?w=400",
        "description": "A classic American novel set in the Jazz Age, exploring themes of wealth, love, and the American Dream."
    },
    {
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "isbn": "978-0061120084",
        "price": "18.99",
        "stock": 45,
        "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400",
        "description": "A powerful story of racial injustice and childhood innocence in the American South."
    },
    {
        "title": "1984",
        "author": "George Orwell",
        "isbn": "978-0451524935",
        "price": "16.99",
        "stock": 60,
        "image_url": "https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=400",
        "description": "A dystopian social science fiction novel and cautionary tale about totalitarianism."
    },
    {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "isbn": "978-0141439518",
        "price": "14.99",
        "stock": 40,
        "image_url": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400",
        "description": "A romantic novel of manners that critiques the British landed gentry at the end of the 18th century."
    },
    {
        "title": "The Catcher in the Rye",
        "author": "J.D. Salinger",
        "isbn": "978-0316769174",
        "price": "17.99",
        "stock": 35,
        "image_url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400",
        "description": "A story about teenage rebellion and alienation narrated by Holden Caulfield."
    },
    {
        "title": "Harry Potter and the Sorcerer's Stone",
        "author": "J.K. Rowling",
        "isbn": "978-0590353427",
        "price": "24.99",
        "stock": 100,
        "image_url": "https://images.unsplash.com/photo-1551029506-0807df4e2031?w=400",
        "description": "The first novel in the Harry Potter series, following a young wizard's adventures."
    },
    {
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "isbn": "978-0547928227",
        "price": "19.99",
        "stock": 55,
        "image_url": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400",
        "description": "A fantasy adventure about Bilbo Baggins' journey to help reclaim a treasure."
    },
    {
        "title": "The Lord of the Rings",
        "author": "J.R.R. Tolkien",
        "isbn": "978-0544003415",
        "price": "29.99",
        "stock": 45,
        "image_url": "https://images.unsplash.com/photo-1621351183012-e2f9972dd9bf?w=400",
        "description": "An epic high-fantasy novel following the quest to destroy the One Ring."
    },
    {
        "title": "The Da Vinci Code",
        "author": "Dan Brown",
        "isbn": "978-0307474278",
        "price": "16.99",
        "stock": 50,
        "image_url": "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=400",
        "description": "A mystery thriller involving symbology, art history, and Christianity."
    },
    {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "isbn": "978-0062315007",
        "price": "15.99",
        "stock": 70,
        "image_url": "https://images.unsplash.com/photo-1589998059171-988d887df646?w=400",
        "description": "A philosophical book about following your dreams and listening to your heart."
    },
    {
        "title": "Sapiens: A Brief History of Humankind",
        "author": "Yuval Noah Harari",
        "isbn": "978-0062316097",
        "price": "22.99",
        "stock": 60,
        "image_url": "https://images.unsplash.com/photo-1519682337058-a94d519337bc?w=400",
        "description": "An exploration of the history of humanity from the Stone Age to the modern age."
    },
    {
        "title": "Educated",
        "author": "Tara Westover",
        "isbn": "978-0399590504",
        "price": "18.99",
        "stock": 40,
        "image_url": "https://images.unsplash.com/photo-1532012197267-da84d127e765?w=400",
        "description": "A memoir about a woman who grows up in a survivalist family and eventually earns a PhD."
    },
    {
        "title": "Atomic Habits",
        "author": "James Clear",
        "isbn": "978-0735211292",
        "price": "21.99",
        "stock": 80,
        "image_url": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400",
        "description": "A practical guide to building good habits and breaking bad ones."
    },
    {
        "title": "The Midnight Library",
        "author": "Matt Haig",
        "isbn": "978-0525559474",
        "price": "17.99",
        "stock": 45,
        "image_url": "https://images.unsplash.com/photo-1491841573634-28140fc7ced7?w=400",
        "description": "A novel about a library between life and death where you can try different versions of your life."
    },
    {
        "title": "Where the Crawdads Sing",
        "author": "Delia Owens",
        "isbn": "978-0735219090",
        "price": "19.99",
        "stock": 55,
        "image_url": "https://images.unsplash.com/photo-1497633762265-9d179a990aa6?w=400",
        "description": "A mystery and coming-of-age story about a girl who raised herself in the marshes."
    }
]

# Sample catalog/product data
products_data = [
    {
        "name": "Classic Literature Collection",
        "description": "A curated collection of timeless classics",
        "category": "book",
        "price": "99.99",
        "stock": 20,
        "image_url": "https://images.unsplash.com/photo-1457369804613-52c61a468e7d?w=400"
    },
    {
        "name": "Modern Fiction Bundle",
        "description": "Contemporary bestsellers in one package",
        "category": "book",
        "price": "79.99",
        "stock": 25,
        "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400"
    },
    {
        "name": "Self-Help Essentials",
        "description": "Top self-improvement books for personal growth",
        "category": "book",
        "price": "89.99",
        "stock": 30,
        "image_url": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400"
    }
]

def populate_books():
    """Populate book service with sample books"""
    print("📚 Populating Book Service...")
    created = 0
    for book in books_data:
        try:
            response = requests.post(f"{BOOK_SERVICE}/api/books/", json=book)
            if response.status_code in [200, 201]:
                created += 1
                print(f"✓ Created: {book['title']}")
            else:
                print(f"✗ Failed to create {book['title']}: {response.status_code}")
        except Exception as e:
            print(f"✗ Error creating {book['title']}: {e}")
    print(f"✅ Created {created}/{len(books_data)} books\n")

def populate_catalog():
    """Populate catalog service with sample products"""
    print("📦 Populating Catalog Service...")
    created = 0
    for product in products_data:
        try:
            response = requests.post(f"{CATALOG_SERVICE}/api/products/", json=product)
            if response.status_code in [200, 201]:
                created += 1
                print(f"✓ Created: {product['name']}")
            else:
                print(f"✗ Failed to create {product['name']}: {response.status_code}")
        except Exception as e:
            print(f"✗ Error creating {product['name']}: {e}")
    print(f"✅ Created {created}/{len(products_data)} products\n")

def populate_customers():
    """Populate customer service with sample customers"""
    print("👥 Populating Customer Service...")
    customers_data = [
        {"name": "John Doe", "email": "john.doe@example.com", "phone": "+1-555-0101", "address": "123 Main St, New York, NY 10001"},
        {"name": "Jane Smith", "email": "jane.smith@example.com", "phone": "+1-555-0102", "address": "456 Oak Ave, Los Angeles, CA 90001"},
        {"name": "Bob Johnson", "email": "bob.johnson@example.com", "phone": "+1-555-0103", "address": "789 Pine Rd, Chicago, IL 60601"},
        {"name": "Alice Williams", "email": "alice.williams@example.com", "phone": "+1-555-0104", "address": "321 Elm St, Houston, TX 77001"},
        {"name": "Charlie Brown", "email": "charlie.brown@example.com", "phone": "+1-555-0105", "address": "654 Maple Dr, Phoenix, AZ 85001"}
    ]
    
    created = 0
    for customer in customers_data:
        try:
            response = requests.post(f"{CUSTOMER_SERVICE}/api/customers/", json=customer)
            if response.status_code in [200, 201]:
                created += 1
                print(f"✓ Created: {customer['name']}")
            else:
                print(f"✗ Failed to create {customer['name']}: {response.status_code}")
        except Exception as e:
            print(f"✗ Error creating {customer['name']}: {e}")
    print(f"✅ Created {created}/{len(customers_data)} customers\n")

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 Starting Data Population")
    print("=" * 60)
    print()
    
    try:
        populate_books()
        populate_catalog()
        populate_customers()
        
        print("=" * 60)
        print("✅ Data Population Complete!")
        print("=" * 60)
        print("\n📊 Summary:")
        print(f"   • {len(books_data)} books added to Book Service")
        print(f"   • {len(products_data)} products added to Catalog Service")
        print(f"   • 5 customers added to Customer Service")
        print("\n🌐 You can now browse the data at http://localhost:8000")
        
    except Exception as e:
        print(f"\n❌ Error during population: {e}")
