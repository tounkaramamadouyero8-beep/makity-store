from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from ecom.models import Category, Product, Cart, Wishlist
from decimal import Decimal
from datetime import datetime

class Command(BaseCommand):
    help = 'Charge des données de test dans la base de données'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Chargement des données de test...'))
        
        # Créer des catégories
        categories_data = [
            {'name': 'Électronique', 'description': 'Produits électroniques et informatique'},
            {'name': 'Vêtements', 'description': 'Vêtements pour hommes et femmes'},
            {'name': 'Accessoires', 'description': 'Accessoires de mode'},
            {'name': 'Livres', 'description': 'Livres et ebooks'},
            {'name': 'Sports', 'description': 'Équipement sportif'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['name']] = cat
            if created:
                self.stdout.write(f"✓ Catégorie créée: {cat_data['name']}")
        
        # Créer des produits
        products_data = [
            {
                'name': 'Laptop Pro 15',
                'category': 'Électronique',
                'price': Decimal('999.99'),
                'old_price': Decimal('1299.99'),
                'quantity': 50,
                'description': 'Laptop haute performance avec processeur dernière génération',
                'short_description': 'Laptop haute performance',
                'is_featured': True,
            },
            {
                'name': 'Smartphone XL',
                'category': 'Électronique',
                'price': Decimal('799.99'),
                'old_price': Decimal('999.99'),
                'quantity': 100,
                'description': 'Smartphone avec écran AMOLED et caméra 108MP',
                'short_description': 'Smartphone haut de gamme',
                'is_featured': True,
            },
            {
                'name': 'Montre Connectée',
                'category': 'Accessoires',
                'price': Decimal('299.99'),
                'quantity': 75,
                'description': 'Montre connectée avec suivi santé',
                'short_description': 'Montre intelligente',
                'is_featured': False,
            },
            {
                'name': 'T-Shirt Casual',
                'category': 'Vêtements',
                'price': Decimal('29.99'),
                'quantity': 200,
                'description': 'T-shirt confortable en coton 100%',
                'short_description': 'T-shirt casual',
                'is_featured': False,
            },
            {
                'name': 'Jeans Premium',
                'category': 'Vêtements',
                'price': Decimal('79.99'),
                'old_price': Decimal('99.99'),
                'quantity': 150,
                'description': 'Jeans premium avec coupe moderne',
                'short_description': 'Jeans de qualité',
                'is_featured': False,
            },
            {
                'name': 'Sac à Dos',
                'category': 'Accessoires',
                'price': Decimal('49.99'),
                'quantity': 100,
                'description': 'Sac à dos ergonomique avec compartiments',
                'short_description': 'Sac à dos pratique',
                'is_featured': False,
            },
            {
                'name': 'Python pour Débutants',
                'category': 'Livres',
                'price': Decimal('34.99'),
                'quantity': 50,
                'description': 'Guide complet pour apprendre Python',
                'short_description': 'Livre de programmation',
                'is_featured': False,
            },
            {
                'name': 'Haltères Réglables',
                'category': 'Sports',
                'price': Decimal('199.99'),
                'quantity': 30,
                'description': 'Haltères réglables 2-20 kg',
                'short_description': 'Équipement fitness',
                'is_featured': True,
            },
        ]
        
        for prod_data in products_data:
            category = categories[prod_data.pop('category')]
            prod, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={**prod_data, 'category': category}
            )
            if created:
                self.stdout.write(f"✓ Produit créé: {prod_data['name']}")
        
        # Créer un utilisateur de test
        user, created = User.objects.get_or_create(
            username='demo',
            defaults={
                'email': 'demo@example.com',
                'first_name': 'Demo',
                'last_name': 'User',
            }
        )
        if created:
            user.set_password('demo123')
            user.save()
            self.stdout.write(f"✓ Utilisateur créé: demo / demo123")
        
        # Créer panier et wishlist pour l'utilisateur
        Cart.objects.get_or_create(user=user)
        Wishlist.objects.get_or_create(user=user)
        
        self.stdout.write(self.style.SUCCESS('✓ Données de test chargées avec succès!'))
        self.stdout.write(self.style.WARNING('\nAccédez à l\'admin: http://localhost:8000/admin/'))
        self.stdout.write(self.style.WARNING('Créez un superutilisateur: python manage.py createsuperuser'))
