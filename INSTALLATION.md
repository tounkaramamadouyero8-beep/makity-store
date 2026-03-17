# 🚀 Guide d'Installation - MaKity Store

Ce guide vous aidera à installer et configurer MaKity Store sur votre machine.

## 📋 Prérequis

- **Python 3.8 ou supérieur** (vérifier avec `python --version`)
- **pip** (gestionnaire de paquets Python, généralement inclus avec Python)
- **Git** (optionnel, pour cloner le projet)

## 🔧 Installation Étape par Étape

### Étape 1: Préparer l'environnement

#### Sur Windows:

```bash
# Ouvrir Command Prompt ou PowerShell dans le dossier du projet
cd C:\chemin\vers\makity
```

#### Sur Mac/Linux:

```bash
# Ouvrir Terminal et naviguer au dossier
cd /chemin/vers/makity
```

### Étape 2: Créer un environnement virtuel

#### Sur Windows:

```bash
python -m venv env
env\Scripts\activate.bat
```

#### Sur Mac/Linux:

```bash
python3 -m venv env
source env/bin/activate
```

Vous devriez voir `(env)` au début de votre ligne de commande.

### Étape 3: Installer les dépendances

```bash
pip install -r requirements.txt
```

Attendez que l'installation se termine (cela peut prendre quelques minutes).

### Étape 4: Créer les migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

Cela créera la base de données SQLite et les tables nécessaires.

### Étape 5: Créer un compte administrateur

```bash
python manage.py createsuperuser
```

Suivez les instructions:
- **Username**: Entrez votre nom d'utilisateur (ex: `admin`)
- **Email**: Votre adresse email (ex: `admin@example.com`)
- **Password**: Votre mot de passe (saisissez 2 fois)

### Étape 6: Charger les données de test (optionnel)

```bash
python manage.py load_test_data
```

Cela créera:
- 5 catégories de produits
- 8 produits d'exemple
- 1 utilisateur de test (demo/demo123)

### Étape 7: Lancer le serveur

```bash
python manage.py runserver
```

Vous verrez:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

## 🌐 Accéder à l'Application

Ouvrez votre navigateur et visitez:

- **Site Principal**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Produits**: http://127.0.0.1:8000/products/
- **Panier**: http://127.0.0.1:8000/cart/

## 🔑 Identifiants de Test

Si vous avez chargé les données de test:

**Admin Panel:**
- Username: `admin` (ou ce que vous avez choisi)
- Password: (ce que vous avez défini)

**Utilisateur Demo:**
- Username: `demo`
- Password: `demo123`

## 📦 Fichiers Important

```
makity/
├── manage.py                # Fichier de gestion Django
├── requirements.txt         # Dépendances Python
├── db.sqlite3              # Base de données (créée après migration)
├── shop/
│   ├── settings.py         # Configuration principale
│   ├── urls.py            # Routes principales
│   └── wsgi.py
├── ecom/                    # Application e-commerce
│   ├── models.py           # Modèles de données
│   ├── views.py            # Vues
│   ├── urls.py             # Routes app
│   ├── admin.py            # Admin Django
│   └── management/
│       └── commands/
│           └── load_test_data.py
├── templates/               # Templates HTML
├── static/                  # CSS et JavaScript
├── media/                   # Images uploadées
└── README.md               # Documentation
```

## 🐛 Résolution de Problèmes

### Erreur: "Python not found"
- Assurez-vous que Python est installé
- Sur Windows, ajoutez Python à PATH lors de l'installation

### Erreur: "ModuleNotFoundError: No module named 'django'"
- Assurez-vous que l'environnement virtuel est activé
- Réinstallez les dépendances: `pip install -r requirements.txt`

### Erreur: "Port 8000 already in use"
- Utilisez un autre port: `python manage.py runserver 8001`

### La base de données est corrompue
- Supprimez `db.sqlite3`
- Relancez les migrations: `python manage.py migrate`

### Les images ne s'affichent pas
- Assurez-vous que les fichiers statiques sont collectés
- Lancez: `python manage.py collectstatic`

## 🎯 Prochaines Étapes

1. **Explorez l'Admin**:
   - Allez à http://127.0.0.1:8000/admin/
   - Créez des catégories et produits

2. **Testez le Site**:
   - Visitez la page d'accueil
   - Parcourez les produits
   - Créez un compte

3. **Personnalisez**:
   - Modifiez `static/css/style.css` pour les couleurs
   - Changez le nom du site dans `templates/ecom/base.html`

## 📚 Ressources Utiles

- [Documentation Django](https://docs.djangoproject.com/)
- [Bootstrap 5 Docs](https://getbootstrap.com/docs/5.0/)
- [Python Documentation](https://docs.python.org/3/)

## 🆘 Besoin d'Aide?

Si vous rencontrez des problèmes:

1. Vérifiez que tous les prérequis sont installés
2. Consultez les erreurs affichées dans la console
3. Assurez-vous que l'environnement virtuel est activé
4. Réinstallez les dépendances si nécessaire

## ✅ Vérification de l'Installation

Pour vérifier que tout fonctionne:

```bash
# Vérifier Python
python --version

# Vérifier Django
python -m django --version

# Lancer les tests
python manage.py test
```

---

**Vous êtes prêt! Commencez à explorer MaKity Store! 🎉**
