from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.db.models import Q, Avg, Count
from django.http import JsonResponse, HttpResponseRedirect
from django.urls import reverse_lazy
from django.contrib import messages
from django import forms
from django.utils import timezone
from .models import SiteSettings,ContactMessage
from .models import FAQ
from decimal import Decimal
import uuid
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from .models import Address
from .models import (
    Product, Category, Cart, CartItem, Order, OrderItem, 
    Review, Wishlist, Address, Coupon
)
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Address


class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['full_name', 'phone', 'street', 'city', 'postal_code', 'country', 'is_default']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'street': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'is_default': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


# ==================== Accueil ====================
def home(request):
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:8]
    new_products = Product.objects.filter(is_active=True).order_by('-created_at')[:8]
    categories = Category.objects.all()[:6]
    
    context = {
        'featured_products': featured_products,
        'new_products': new_products,
        'categories': categories,
    }
    return render(request, 'ecom/index.html', context)


# ==================== Produits ====================
class ProductListView(ListView):
    model = Product
    template_name = 'ecom/products/product_list.html'
    context_object_name = 'products'
    paginate_by = 12
    
    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True)
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(short_description__icontains=search_query)
            )
        
        sort_by = self.request.GET.get('sort', '-created_at')
        if sort_by in ['price', '-price', 'rating', '-rating', '-created_at']:
            queryset = queryset.order_by(sort_by)
        
        min_price = self.request.GET.get('min_price')
        max_price = self.request.GET.get('max_price')
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['search_query'] = self.request.GET.get('q', '')
        context['sort_by'] = self.request.GET.get('sort', '-created_at')
        return context


class ProductDetailView(DetailView):
    model = Product
    template_name = 'ecom/products/product_detail.html'
    context_object_name = 'product'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.get_object()
        context['reviews'] = product.product_reviews.all()
        context['related_products'] = Product.objects.filter(
            category=product.category,
            is_active=True
        ).exclude(id=product.id)[:4]
        
        if self.request.user.is_authenticated:
            wishlist = getattr(self.request.user, 'wishlist', None)
            context['is_wishlisted'] = wishlist and product in wishlist.products.all() if wishlist else False
        
        return context


# ==================== Panier ====================
# CORRECTION: login_url='ecom:login'
@login_required(login_url='ecom:login')
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    context = {
        'cart': cart,
        'cart_items': cart.items.all(),
        'total': cart.get_total(),
        'items_count': cart.get_items_count(),
    }
    return render(request, 'ecom/cart.html', context)

from django.http import JsonResponse
from django.contrib import messages

@login_required(login_url='ecom:login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    # Récupération de la quantité (sécurisée)
    try:
        quantity = int(request.POST.get('quantity', 1))
    except (ValueError, TypeError):
        quantity = 1

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': quantity}
    )
    
    if not created:
        cart_item.quantity += quantity
        cart_item.save()
    
    # On garde le message pour les cas sans AJAX
    messages.success(request, f"{product.name} a été ajouté au panier !")
    
    # Vérification AJAX
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'status': 'success', 
            'cart_count': cart.get_items_count(), # Assurez-vous que cette méthode existe dans votre modèle Cart
            'product_name': product.name
        })
    
    return redirect('ecom:cart')


@login_required(login_url='ecom:login')
def update_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart=request.user.cart)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0:
        cart_item.quantity = quantity
        cart_item.save()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'item_total': float(cart_item.get_total()),
            'cart_total': float(request.user.cart.get_total())
        })
    
    # CORRECTION: redirect('ecom:cart')
    return redirect('ecom:cart')


@login_required(login_url='ecom:login')
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart=request.user.cart)
    cart_item.delete()
    messages.success(request, "Article supprimé du panier!")
    
    # CORRECTION: redirect('ecom:cart')
    return redirect('ecom:cart')


# ==================== Wishlist ====================
@login_required(login_url='ecom:login')
def wishlist_view(request):
    wishlist, created = Wishlist.objects.get_or_create(user=request.user)
    context = {'wishlist_products': wishlist.products.all()}
    return render(request, 'ecom/wishlist.html', context)


@login_required(login_url='ecom:login')
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist, created = Wishlist.objects.get_or_create(user=request.user)
    wishlist.products.add(product)
    messages.success(request, f"{product.name} a été ajouté à votre wishlist!")
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True})
    
    # CORRECTION: redirect('ecom:product-detail')
    return redirect('ecom:product-detail', slug=product.slug)


@login_required(login_url='ecom:login')
def remove_from_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist = getattr(request.user, 'wishlist', None)
    if wishlist:
        wishlist.products.remove(product)
        messages.success(request, "Article supprimé de la wishlist!")
    
    # CORRECTION: redirect('ecom:wishlist')
    return redirect('ecom:wishlist')


# ==================== Commandes ====================
@login_required(login_url='ecom:login')
def checkout(request):
    cart = getattr(request.user, 'cart', None)
    if not cart or not cart.items.exists():
        messages.error(request, "Votre panier est vide!")
        return redirect('ecom:products')
    
    addresses = request.user.addresses.all()
    
    if request.method == 'POST':
        shipping_address_id = request.POST.get('shipping_address')
        billing_address_id = request.POST.get('billing_address')
        
        if not shipping_address_id or not billing_address_id:
            messages.error(request, "Veuillez sélectionner les adresses!")
            return redirect('ecom:checkout')
        
        shipping_addr = get_object_or_404(Address, id=shipping_address_id, user=request.user)
        billing_addr = get_object_or_404(Address, id=billing_address_id, user=request.user)
        
        order_number = f"ORD-{uuid.uuid4().hex[:10].upper()}"
        subtotal = cart.get_total()
        shipping_cost = Decimal('20000')  # Livraison fixe à 20000 GNF pour Conakry
        tax = Decimal('0')  # Pas de TVA
        total = subtotal + shipping_cost + tax
        
        order = Order.objects.create(
            user=request.user,
            order_number=order_number,
            shipping_address=str(shipping_addr),
            billing_address=str(billing_addr),
            subtotal=subtotal,
            shipping_cost=shipping_cost,
            tax=tax,
            total=total,
            email=request.user.email,
            phone=shipping_addr.phone
        )
        
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order, product=item.product,
                quantity=item.quantity, price=item.product.price
            )
            item.product.quantity -= item.quantity
            item.product.save()
        
        cart.items.all().delete()
        messages.success(request, f"Commande réussie! N°: {order_number}")
        # CORRECTION: redirect('ecom:order-detail')
        return redirect('ecom:order-detail', order_id=order.id)
    
    return render(request, 'ecom/checkout.html', {'cart': cart, 'addresses': addresses, 'total': cart.get_total()})


@login_required(login_url='ecom:login')
def order_list(request):
    orders = request.user.orders.all().order_by('-created_at')
    return render(request, 'ecom/orders/order_list.html', {'orders': orders})


@login_required(login_url='ecom:login')
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'ecom/orders/order_detail.html', {'order': order, 'items': order.items.all()})


# ==================== Authentification ====================
def register(request):
    if request.method == 'POST':
        # ... (votre logique de validation reste la même)
        user = User.objects.create_user(
            username=request.POST.get('username'),
            email=request.POST.get('email'),
            password=request.POST.get('password')
        )
        Cart.objects.create(user=user)
        Wishlist.objects.create(user=user)
        messages.success(request, "Inscription réussie!")
        # CORRECTION: redirect('ecom:login')
        return redirect('ecom:login')
    return render(request, 'ecom/auth/register.html')


def login_view(request):
    if request.method == 'POST':
        user = authenticate(request, username=request.POST.get('username'), password=request.POST.get('password'))
        if user:
            login(request, user)
            # CORRECTION: redirect('ecom:home')
            return redirect(request.GET.get('next', 'ecom:home'))
        messages.error(request, "Identifiants invalides!")
    return render(request, 'ecom/auth/login.html')


def logout_view(request):
    logout(request)
    messages.success(request, "Déconnecté!")
    # CORRECTION: redirect('ecom:home')
    return redirect('ecom:home')


# ==================== Profil & Avis ====================
@login_required(login_url='ecom:login')
def profile(request):
    return render(request, 'ecom/profile.html', {
        'user': request.user,
        'addresses': request.user.addresses.all(),
        'orders': request.user.orders.all()[:5],
    })

@login_required(login_url='ecom:login')
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        Review.objects.update_or_create(
            user=request.user, product=product,
            defaults={
                'rating': int(request.POST.get('rating')),
                'title': request.POST.get('title'),
                'comment': request.POST.get('comment'),
                'is_verified': True
            }
        )
        messages.success(request, "Merci pour votre avis!")
        # CORRECTION: redirect('ecom:product-detail')
        return redirect('ecom:product-detail', slug=product.slug)
    return render(request, 'ecom/add_review.html', {'product': product})

@login_required(login_url='ecom:login')
def edit_profile(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.save()
        messages.success(request, "Profil mis à jour !")
        return redirect('ecom:profile')
    return render(request, 'ecom/auth/edit_profile.html')


@login_required(login_url='ecom:login')
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            # Important : maintient la session active après le changement
            update_session_auth_hash(request, user)
            messages.success(request, 'Votre mot de passe a été mis à jour avec succès !')
            return redirect('ecom:profile')
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'ecom/auth/change_password.html', {'form': form})

# ecom/views.py
@login_required
def add_address(request):
    if request.method == 'POST':
        # Récupérer les données du formulaire
        full_name = request.POST.get('full_name')
        street = request.POST.get('street')
        postal_code = request.POST.get('postal_code')
        city = request.POST.get('city')
        country = request.POST.get('country', 'Guinée')
        phone = request.POST.get('phone')
        is_default = request.POST.get('is_default') == 'on'
        
        # Validation basique
        if not all([full_name, street, postal_code, city, phone]):
            messages.error(request, 'Tous les champs sont obligatoires.')
            return render(request, 'ecom/add_address.html')
        
        # Si c'est la première adresse, la définir par défaut
        if not Address.objects.filter(user=request.user).exists():
            is_default = True
        
        # Si on définit celle-ci comme par défaut, enlever le statut par défaut des autres
        if is_default:
            Address.objects.filter(user=request.user, is_default=True).update(is_default=False)
        
        # Créer l'adresse
        address = Address.objects.create(
            user=request.user,
            full_name=full_name,
            street=street,
            postal_code=postal_code,
            city=city,
            country=country,
            phone=phone,
            is_default=is_default
        )
        
        messages.success(request, 'Adresse ajoutée avec succès!')
        
        # Rediriger vers la page précédente (checkout) ou la page de profil
        next_url = request.GET.get('next', 'ecom:profile')
        return redirect(next_url)
    
    return render(request, 'ecom/add_address.html')

@login_required
def edit_address(request, pk):
    address = get_object_or_404(Address, pk=pk)

    if request.method == "POST":
        form = AddressForm(request.POST, instance=address)
        if form.is_valid():
            form.save()
            return redirect('ecom:profile')  # adapte si namespace
    else:
        form = AddressForm(instance=address)

    return render(request, 'ecom/edit_address.html', {'form': form})

@login_required
def delete_address(request, pk):
    address = get_object_or_404(Address, pk=pk, user=request.user)
    address.delete()
    return redirect('ecom:profile')


def faq_view(request):
    # On récupère toutes les FAQs actives, triées par l'ordre défini
    faqs = FAQ.objects.filter(is_active=True).order_by('category', 'order')
    return render(request, 'ecom/faq.html', {'faqs': faqs})

def contact_view(request):
    settings = SiteSettings.objects.first()
    context = {
        'settings': settings}
    if request.method == 'POST':
        # Ici vous pouvez traiter le formulaire de contact
        # Par exemple, envoyer un email ou sauvegarder en base
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        # Sauvegarde dans la base de données
        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        # Pour l'instant, on affiche juste un message de succès
        messages.success(request, 'Votre message a été envoyé avec succès ! Nous vous répondrons dans les plus brefs délais.')
        return redirect('ecom:contact')

    return render(request, 'ecom/contact.html',context)