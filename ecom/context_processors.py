from .models import SiteImage
from .models import SiteSettings


def site_images(request):
    """Expose des images gérées via l'admin à tous les templates.

    Usage en template:
        {% if site_images.logo %}
            <img src="{{ site_images.logo.image.url }}" alt="{{ site_images.logo.alt_text }}">
        {% endif %}

    La clé (slug) doit être unique pour identifier chaque image.
    """
    images = SiteImage.objects.filter(is_active=True)
    return {
        'site_images': {img.key: img for img in images}
    }

def site_info(request):
    return {
        'site_settings': SiteSettings.objects.first()
    }