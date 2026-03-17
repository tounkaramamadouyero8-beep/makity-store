from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.contrib.admin.models import LogEntry, ADDITION
from django.contrib.contenttypes.models import ContentType

from .models import Cart, Wishlist, Order

User = get_user_model()

@receiver(post_save, sender=User)
def create_cart_and_wishlist(sender, instance, created, **kwargs):
    """Créer un panier et une wishlist quand un nouvel utilisateur est créé"""
    if created:
        Cart.objects.get_or_create(user=instance)
        Wishlist.objects.get_or_create(user=instance)


@receiver(post_save, sender=Order)
def notify_admin_on_new_order(sender, instance, created, **kwargs):
    """Créer une entrée de log admin lorsque une nouvelle commande est passée."""
    if not created:
        return

    # Utiliser un superutilisateur comme acteur pour que la notification apparaisse
    # dans la section « Recent actions » de l'admin.
    admin_user = User.objects.filter(is_superuser=True).first() or instance.user or User.objects.filter(is_staff=True).first()
    if not admin_user:
        return

    ct = ContentType.objects.get_for_model(instance)
    LogEntry.objects.log_action(
        user_id=admin_user.pk,
        content_type_id=ct.pk,
        object_id=instance.pk,
        object_repr=str(instance),
        action_flag=ADDITION,
        change_message="Nouvelle commande passée",
    )
