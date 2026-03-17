# MaKity Store - E-Commerce Professionnel

Une plateforme e-commerce moderne et complète construite avec Django, Bootstrap 5 et une base de données SQLite.

## 🚀 Caractéristiques Principales

### Produits & Catégories
- Gestion complète des produits avec catégories
- Système de notation et avis clients
- Images multiples par produit
- Statut de stock automatique (En stock, Stock faible, Rupture)
- Réductions et prix d'origine
- Produits en vedette

### Panier & Commandes
- Panier d'achat persistant
- Gestion des quantités
- Système de commandes complet
- Historique des commandes
- Statut de livraison et paiement

### Utilisateurs
- Authentification sécurisée
- Profil utilisateur
- Gestion des adresses
- Wishlist/Favoris
- Historique des commandes

### Interface D'administration
- Panneaux d'administration intuitifs
- Gestion des produits, catégories, commandes
- Gestion des coupons de réduction
- Vue des avis clients

## 📋 Configuration Requise

- Python 3.8+
- Django 4.2
- Pillow (pour les images)

## 🛠️ Installation

### 1. Cloner le projet ou accéder au répertoire

```bash
cd makity
```

### 2. Créer un environnement virtuel (si pas déjà fait)

```bash
python -m venv env
source env/bin/activate  # Sur Windows: env\Scripts\activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Appliquer les migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Créer un superutilisateur (administrateur)

```bash
python manage.py createsuperuser
```

Suivez les instructions pour créer un compte administrateur.

### 6. Collecter les fichiers statiques

```bash
python manage.py collectstatic --noinput
```

### 7. Lancer le serveur

```bash
python manage.py runserver
```

L'application sera accessible à: `http://127.0.0.1:8000/`

## 📊 Structure du Projet

```
makity/
├── shop/                    # Configuration Django
│   ├── settings.py         # Paramètres du projet
│   ├── urls.py            # URLs principales
│   └── wsgi.py
├── ecom/                    # Application e-commerce
│   ├── models.py          # Modèles de données
│   ├── views.py           # Vues et logique
│   ├── urls.py            # URLs de l'app
│   ├── admin.py           # Configuration admin
│   ├── signals.py         # Signaux Django
│   └── migrations/
├── templates/              # Templates HTML
│   └── ecom/
│       ├── base.html
│       ├── index.html
│       ├── products/
│       ├── auth/
│       ├── orders/
│       └── ...
├── static/                 # Fichiers statiques
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── media/                  # Images uploadées
├── manage.py
└── requirements.txt
```

## 🗄️ Modèles de Données

### Produits
- `Category` - Catégories de produits
- `Product` - Produits avec prix, stock, images
- `ProductImage` - Galerie d'images
- `Review` - Avis clients

### Panier & Commandes
- `Cart` - Paniers des utilisateurs
- `CartItem` - Articles du panier
- `Order` - Commandes
- `OrderItem` - Articles des commandes

### Utilisateurs
- `Wishlist` - Listes de souhaits
- `Address` - Adresses sauvegardées
- `Coupon` - Codes de réduction

## 🖥️ Accès Admin

1. Allez à: `http://127.0.0.1:8000/admin/`
2. Connectez-vous avec vos identifiants superutilisateur
3. Gérez les produits, catégories, commandes, etc.

## 📱 URLs Principales

- `/` - Accueil
- `/products/` - Liste des produits
- `/product/<slug>/` - Détail d'un produit
- `/cart/` - Panier
- `/checkout/` - Paiement
- `/orders/` - Mes commandes
- `/wishlist/` - Ma wishlist
- `/profile/` - Mon profil
- `/login/` - Connexion
- `/register/` - Inscription
- `/admin/` - Administration

## 🎨 Personnalisation

### Ajouter des Produits

1. Allez à l'admin
2. Cliquez sur "Produits"
3. Cliquez sur "Ajouter un produit"
4. Remplissez les informations et sauvegardez

### Ajouter des Catégories

1. Allez à l'admin
2. Cliquez sur "Catégories"
3. Cliquez sur "Ajouter une catégorie"

### Personnaliser les Couleurs

Éditez `static/css/style.css` et modifiez les variables CSS:

```css
:root {
    --primary-color: #007bff;
    --secondary-color: #6c757d;
    --success-color: #28a745;
    /* ... etc */
}
```

## 🔒 Sécurité

- CSRF protection activée
- Mots de passe hashés
- Authentification requise pour le panier/commandes
- Validation des formulaires

## 🚀 Déploiement

Pour déployer en production:

1. Définir `DEBUG = False` dans `settings.py`
2. Configurer `ALLOWED_HOSTS`
3. Utiliser une base de données PostgreSQL
4. Utiliser un serveur web comme Gunicorn
5. Configurer les variables d'environnement

## 📝 Notes

- Les images doivent être uploadées via l'admin
- Le système de paiement est mock (à implémenter avec Stripe/PayPal)
- Les emails ne sont pas configurés (à implémenter avec SMTP)

## 🤝 Support

Pour toute question ou problème, consultez la documentation Django:
https://docs.djangoproject.com/

## 📄 Licence

Ce projet est fourni à titre d'exemple éducatif.

---

**Créé avec ❤️ par MaKity** - Votre boutique en ligne professionnelle
