import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop.settings')
django.setup()

from ecom.models import Product, Category
from decimal import Decimal

# Récupérer la catégorie existante
category = Category.objects.get(name='Électronique')  # adaptez le nom

# Ajouter les produits
products = [
    {'name': 'Produit 1', 'price': Decimal('99.99'), 'quantity': 10},
    {'name': 'Produit 2', 'price': Decimal('149.99'), 'quantity': 15},
    {'name': 'Produit 3', 'price': Decimal('199.99'), 'quantity': 20},
]

for p in products:
    Product.objects.create(
        name=p['name'],
        category=category,
        price=p['price'],
        quantity=p['quantity'],
        description='Description...',
    )
    print(f"✓ {p['name']} ajouté")