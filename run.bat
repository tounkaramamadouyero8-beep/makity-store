@echo off
REM Script de démarrage du projet MaKity Store

REM Activer l'environnement virtuel
call env\Scripts\activate.bat

REM Installer les dépendances
pip install -r requirements.txt

REM Appliquer les migrations
python manage.py makemigrations
python manage.py migrate

REM Créer un superutilisateur (optionnel)
REM python manage.py createsuperuser

REM Lancer le serveur
python manage.py runserver
