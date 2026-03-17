import json
from datetime import timedelta
from django.contrib import admin
from django.db.models import Sum
from django.db.models.functions import TruncDate
from django.utils import timezone
from django.utils.html import format_html
from django.http import HttpResponse
from .models import SiteSettings,ContactMessage
from .models import (
    Category, Product, ProductImage, Review, Cart, CartItem,
    Order, OrderItem, Wishlist, Coupon, Address, FAQ, SiteImage
)

# 1. DÉFINITION DE LA CLASSE ADMIN PERSONNALISÉE
class MyAdminSite(admin.AdminSite):
    site_header = "Amazon Seller Central"
    site_title = "Gestion Boutique"
    index_title = "Tableau de Bord des Ventes"

    def index(self, request, extra_context=None):
        extra_context = extra_context or {}
        
        # Statistiques de base
        extra_context['new_orders_count'] = Order.objects.filter(status='pending').count()
        extra_context['delivered_orders_count'] = Order.objects.filter(status='delivered').count()
        extra_context['cancelled_orders_count'] = Order.objects.filter(status='cancelled').count()
        
        # Chiffre d'affaires total
        revenue = Order.objects.filter(status='delivered').aggregate(Sum('total'))['total__sum']
        extra_context['total_revenue'] = revenue or 0
        
        # Liste des 5 dernières commandes
        extra_context['recent_orders'] = Order.objects.select_related('user').order_by('-created_at')[:5]

        # Données pour le graphique (7 derniers jours)
        last_7_days = timezone.now().date() - timedelta(days=6)
        daily_sales = (
            Order.objects.filter(status='delivered', created_at__date__gte=last_7_days)
            .annotate(date=TruncDate('created_at'))
            .values('date')
            .annotate(total=Sum('total'))
            .order_by('date')
        )

        chart_data = {
            "labels": [sale['date'].strftime('%d %b') for sale in daily_sales],
            "values": [float(sale['total']) for sale in daily_sales]
        }
        extra_context['chart_data_json'] = json.dumps(chart_data)
        
        return super().index(request, extra_context)

# 2. INITIALISATION (Remplacement global)
# Cette ligne est CRUCIALE pour éviter les erreurs 404
admin.site = MyAdminSite()

# 3. ENREGISTREMENT DES MODÈLES
# Note : On utilise admin.site.register car @admin.register peut parfois pointer sur l'ancienne instance

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

class ProductAdmin(admin.ModelAdmin):
    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height:50px; border-radius:4px;" />', obj.image.url)
        return '-'
    image_tag.short_description = 'Aperçu'
    list_display = ['image_tag', 'name', 'category', 'price', 'quantity', 'stock_status', 'is_active']
    list_filter = ['category', 'stock_status', 'is_active']
    list_editable = ['is_active', 'price', 'quantity']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline]
# 4. ADMIN DES COMMANDES AVEC EXPORT CSV
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['product_image', 'product', 'quantity', 'price']
    def product_image(self, obj):
        if obj.product.image:
            return format_html('<img src="{}" style="max-height:40px;" />', obj.product.image.url)
        return '-'
# 4. ADMIN DES COMMANDES AVEC EXPORT CSV
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'user', 'status', 'payment_status', 'total', 'created_at']
    list_filter = ['status', 'payment_status', 'created_at']
    search_fields = ['order_number', 'email', 'phone']
    inlines = [OrderItemInline]
    actions = ['export_as_csv']

    def export_as_csv(self, request, queryset):
        import csv
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename=orders.csv'
        writer = csv.writer(response)
        writer.writerow(['N°', 'Client', 'Statut', 'Total', 'Date'])
        for order in queryset:
            writer.writerow([order.order_number, order.user, order.get_status_display(), order.total, order.created_at])
        return response
# Enregistrement pour les questions fréquentes (FAQ) avec une interface d'administration dédiée
@admin.register(FAQ, site=admin.site) # On l'ajoute à ton instance admin_site
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'category', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['question', 'answer']
# Enregistrement pour les paramètres du site avec une interface d'administration dédiée    
@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # Empêche d'ajouter si une config existe déjà
        return not SiteSettings.objects.exists()
    
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject')
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')
    
# Enregistrement manuel sur la nouvelle instance admin.site
admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(Category)
admin.site.register(Review)
admin.site.register(Cart)
admin.site.register(Wishlist)
admin.site.register(Coupon)
admin.site.register(Address)
admin.site.register(SiteImage)
admin.site.register(SiteSettings)
admin.site.register(ContactMessage)