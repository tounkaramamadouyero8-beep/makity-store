from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Category, Product, Cart, Wishlist

class ProductTestCase(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name='Test Category',
            slug='test-category'
        )
        self.product = Product.objects.create(
            name='Test Product',
            slug='test-product',
            category=self.category,
            price=99.99,
            quantity=10,
            description='Test product description'
        )
    
    def test_product_creation(self):
        self.assertEqual(self.product.name, 'Test Product')
        self.assertEqual(self.product.price, 99.99)
    
    def test_product_slug_auto_generation(self):
        product = Product.objects.create(
            name='Another Product',
            category=self.category,
            price=49.99,
            quantity=5,
            description='Another test product'
        )
        self.assertEqual(product.slug, 'another-product')


class UserAuthenticationTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com'
        )
    
    def test_user_registration(self):
        response = self.client.post(reverse('register'), {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'newpass123',
            'password_confirm': 'newpass123'
        })
        self.assertEqual(User.objects.count(), 2)
    
    def test_user_login(self):
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        self.assertEqual(response.status_code, 302)


class CartTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='cartuser',
            password='cartpass123'
        )
        self.category = Category.objects.create(
            name='Test Category',
            slug='test-category'
        )
        self.product = Product.objects.create(
            name='Test Product',
            slug='test-product',
            category=self.category,
            price=99.99,
            quantity=10,
            description='Test product'
        )
        self.cart = Cart.objects.create(user=self.user)
    
    def test_cart_creation(self):
        self.assertEqual(self.cart.user, self.user)
    
    def test_cart_total(self):
        self.assertEqual(self.cart.get_total(), 0)


class ViewsTestCase(TestCase):
    def setUp(self):
        self.client = Client()
    
    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
    
    def test_products_page(self):
        response = self.client.get(reverse('products'))
        self.assertEqual(response.status_code, 200)

