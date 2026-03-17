from django.urls import path
from . import views

app_name = 'ecom'

urlpatterns = [
    # Accueil
    path('', views.home, name='home'),
    
    # Produits
    path('products/', views.ProductListView.as_view(), name='products'),
    path('products/category/<slug:category_slug>/', views.ProductListView.as_view(), name='category-products'),
    path('product/<slug:slug>/', views.ProductDetailView.as_view(), name='product-detail'),
    
    # Panier
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add-to-cart'),
    path('cart/update/<int:item_id>/', views.update_cart_item, name='update-cart-item'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove-from-cart'),
    
    # Wishlist
    path('wishlist/', views.wishlist_view, name='wishlist'),
    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add-to-wishlist'),
    path('wishlist/remove/<int:product_id>/', views.remove_from_wishlist, name='remove-from-wishlist'),
    
    # Commandes
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.order_list, name='order-list'),
    path('orders/<int:order_id>/', views.order_detail, name='order-detail'),
    
    # Authentification
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    # Changement de mot de passe
    path('password-change/', views.change_password, name='change-password'),
    # Profil
    path('profile/', views.profile, name='profile'),
    #edit profile
    path('profile/edit/', views.edit_profile, name='edit-profile'),
    path('address/edit/<int:pk>/', views.edit_address, name='edit_address'),
    path('address/delete/<int:pk>/', views.delete_address, name='delete_address'),
    # Adresses
     path('add-address/', views.add_address, name='add_address'),
    
    # Avis
    path('product/<int:product_id>/review/', views.add_review, name='add-review'),
    
    #FAQ
    path('faq/', views.faq_view, name='faq'),
    
    # Contact
    path('contact/', views.contact_view, name='contact'),
]
