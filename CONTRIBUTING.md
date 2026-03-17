# 📝 Guide de Contribution - MaKity Store

Merci de votre intérêt pour MaKity Store! Ce guide vous aidera à contribuer au projet.

## 🎯 Comment Contribuer

### 1. Signaler un Bug

Si vous trouvez un bug:
1. Vérifiez que le bug n'a pas déjà été signalé
2. Décrivez précisément le problème
3. Incluez les étapes pour reproduire
4. Mentionnez votre environnement (OS, Python, Django)

### 2. Proposer une Amélioration

Les améliorations sont les bienvenues!
1. Décrivez clairement votre idée
2. Expliquez pourquoi c'est utile
3. Fournissez des exemples si possible

### 3. Soumettre du Code

#### Avant de commencer:
1. Créez une branche pour votre feature
2. Suivez le style de code existant
3. Écrivez des tests pour votre code
4. Assurez-vous que les tests passent

#### Processus:

```bash
# 1. Créer une branche
git checkout -b feature/ma-feature

# 2. Faire vos modifications
# ... votre code ...

# 3. Lancer les tests
python manage.py test

# 4. Commiter vos changements
git add .
git commit -m "Décrire vos changements"

# 5. Pousser vers votre fork
git push origin feature/ma-feature

# 6. Créer une Pull Request
```

## 📋 Standards de Code

### Python/Django
- Suivez [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Utilisez des noms de variables explicites
- Commentez votre code complexe
- Utilisez les type hints quand possible

### Templates HTML
- Utilisez l'indentation de 4 espaces
- Gardez les templates simples et lisibles
- Utilisez les includes pour réduire la duplication
- Validez votre HTML

### CSS/JavaScript
- Utilisez des noms de classe significatifs
- Groupez les styles logiquement
- Minimisez les modifications du DOM
- Testez sur plusieurs navigateurs

## 🧪 Tests

### Écrire des Tests

```python
from django.test import TestCase
from .models import Product

class ProductTestCase(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name='Test Product',
            price=99.99
        )
    
    def test_product_creation(self):
        self.assertEqual(self.product.name, 'Test Product')
```

### Lancer les Tests

```bash
# Tous les tests
python manage.py test

# Tests d'une app
python manage.py test ecom

# Tests d'une classe
python manage.py test ecom.tests.ProductTestCase

# Avec couverture
coverage run --source='ecom' manage.py test
coverage report
```

## 📁 Structure du Projet

```
makity/
├── ecom/                    # App principale
│   ├── models.py           # Modèles de données
│   ├── views.py            # Vues
│   ├── urls.py             # Routes
│   ├── admin.py            # Admin Django
│   └── tests.py            # Tests
├── templates/               # Templates
├── static/                  # Assets
└── docs/                   # Documentation
```

## 🔄 Flux de Travail

1. **Fork** le projet
2. **Clone** votre fork
3. **Créez une branche** pour votre travail
4. **Committez** vos changements
5. **Poussez** votre branche
6. **Soumettez une Pull Request**

## ✅ Checklist avant Submission

- [ ] Votre code suit PEP 8
- [ ] Les tests passent tous
- [ ] Les nouveaux tests sont inclus
- [ ] La documentation est à jour
- [ ] Les messages de commit sont clairs
- [ ] Pas de fichiers debug left-over

## 📚 Documentation

Aidez à améliorer la documentation:
- Clarifiez les instructions
- Corrigez les typos
- Ajoutez des exemples
- Mettez à jour les guides

## 🚀 Idées pour Contribuer

### Facile
- [ ] Corriger des typos
- [ ] Améliorer la documentation
- [ ] Ajouter des tests
- [ ] Optimiser CSS/HTML

### Modéré
- [ ] Ajouter de nouvelles fonctionnalités UI
- [ ] Améliorer les performances
- [ ] Refactoriser du code existant
- [ ] Ajouter de nouveaux tests

### Avancé
- [ ] Intégration paiement (Stripe/PayPal)
- [ ] Système de notification email
- [ ] API REST complète
- [ ] Multi-langue
- [ ] Optimisation base de données

## 🐛 Erreurs Courantes

1. **Oublier de créer une branche**: Toujours créer une branche pour chaque feature
2. **Ne pas tester**: Lancez les tests avant de soumettre
3. **Commit messages peu clairs**: Décrivez ce que vous faites
4. **Code non-formaté**: Suivez le style du projet

## 📞 Besoin d'Aide?

- Consultez la documentation
- Ouvrez une issue
- Posez des questions dans les commentaires
- Contactez les mainteneurs

## 📜 Licence

En contribuant, vous acceptez que votre code soit sous la même licence que le projet.

## 🙏 Merci!

Merci de rendre MaKity Store meilleur! Votre contribution est très appréciée.

---

**Happy Coding! 💻**
