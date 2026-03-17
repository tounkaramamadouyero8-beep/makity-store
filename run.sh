#!/bin/bash
# Script de démarrage du projet MaKity Store

# Activer l'environnement virtuel
source env/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Appliquer les migrations
python manage.py makemigrations
python manage.py migrate

# Lancer le serveur
python manage.py runserver
