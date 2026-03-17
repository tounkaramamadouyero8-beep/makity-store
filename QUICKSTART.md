# 🚀 Quick Start - MaKity Store

Démarrage rapide en 5 minutes!

## Pour Windows (PowerShell ou CMD)

```bash
# 1. Naviguer au dossier
cd C:\path\to\makity

# 2. Créer et activer l'environnement virtuel
python -m venv env
env\Scripts\activate.bat

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Préparer la base de données
python manage.py makemigrations
python manage.py migrate

# 5. Créer un admin
python manage.py createsuperuser

# 6. Charger les données de test
python manage.py load_test_data

# 7. Lancer le serveur
python manage.py runserver
```

Visitez: **http://127.0.0.1:8000/**

## Pour Mac/Linux

```bash
# 1. Naviguer au dossier
cd /path/to/makity

# 2. Créer et activer l'environnement virtuel
python3 -m venv env
source env/bin/activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Préparer la base de données
python manage.py makemigrations
python manage.py migrate

# 5. Créer un admin
python manage.py createsuperuser

# 6. Charger les données de test
python manage.py load_test_data

# 7. Lancer le serveur
python manage.py runserver
```

Visitez: **http://127.0.0.1:8000/**

## Accès Rapide

| Section | URL |
|---------|-----|
| 🏠 Accueil | http://127.0.0.1:8000/ |
| 📦 Produits | http://127.0.0.1:8000/products/ |
| 🛒 Panier | http://127.0.0.1:8000/cart/ |
| ❤️ Wishlist | http://127.0.0.1:8000/wishlist/ |
| 👤 Profil | http://127.0.0.1:8000/profile/ |
| 📋 Commandes | http://127.0.0.1:8000/orders/ |
| 🔐 Admin | http://127.0.0.1:8000/admin/ |

## Identifiants de Test

**Admin:**
- Créé lors du `createsuperuser`

**Demo User (après `load_test_data`):**
- Username: `demo`
- Password: `demo123`

## Prochaines Étapes

1. ✅ L'application est prête!
2. 📸 Créez/uploadez vos produits via l'admin
3. 🎨 Personnalisez le design
4. 📧 Configurez l'email (optionnel)
5. 💳 Intégrez un paiement (Stripe/PayPal)

## Commandes Utiles

```bash
# Créer un utilisateur de test
python manage.py shell
>>> from django.contrib.auth.models import User
>>> User.objects.create_user('test', 'test@example.com', 'test123')

# Charger des données
python manage.py load_test_data

# Lancer les tests
python manage.py test

# Collecter les fichiers statiques
python manage.py collectstatic

# Shell Django
python manage.py shell

# Réinitialiser la BD
rm db.sqlite3
python manage.py migrate
```

## Arrêter le Serveur

Appuyez sur `CTRL + C` dans le terminal

---

**Vous êtes prêt! Profitez de MaKity Store! 🎉**
