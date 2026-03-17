# API Endpoints - MaKity Store

## Endpoints Disponibles

### Produits

#### GET `/products/`
Liste tous les produits avec pagination
- **Paramètres**: `page`, `sort`, `q`, `min_price`, `max_price`
- **Réponse**: Liste des produits

#### GET `/products/category/<category_slug>/`
Liste les produits d'une catégorie
- **Paramètres**: `page`, `sort`, `q`

#### GET `/product/<product_slug>/`
Détails d'un produit spécifique
- **Réponse**: Informations complètes du produit, avis, produits connexes

### Panier

#### GET `/cart/`
Affiche le panier actuel
- **Authentification requise**: Oui
- **Réponse**: Articles du panier et total

#### POST `/cart/add/<product_id>/`
Ajoute un article au panier
- **Authentification requise**: Oui
- **Paramètres**: `quantity` (POST)
- **Réponse**: Redirection vers le panier

#### POST `/cart/update/<item_id>/`
Met à jour la quantité d'un article
- **Authentification requise**: Oui
- **Paramètres**: `quantity` (POST)

#### GET `/cart/remove/<item_id>/`
Supprime un article du panier
- **Authentification requise**: Oui

### Wishlist

#### GET `/wishlist/`
Affiche la liste de souhaits
- **Authentification requise**: Oui

#### POST `/wishlist/add/<product_id>/`
Ajoute un produit à la wishlist
- **Authentification requise**: Oui

#### GET `/wishlist/remove/<product_id>/`
Supprime un produit de la wishlist
- **Authentification requise**: Oui

### Commandes

#### POST `/checkout/`
Valide le panier et crée une commande
- **Authentification requise**: Oui
- **Paramètres**:
  - `shipping_address` (ID de l'adresse)
  - `billing_address` (ID de l'adresse)

#### GET `/orders/`
Liste toutes les commandes de l'utilisateur
- **Authentification requise**: Oui

#### GET `/orders/<order_id>/`
Détails d'une commande spécifique
- **Authentification requise**: Oui

### Authentification

#### POST `/register/`
Crée un nouveau compte
- **Paramètres**:
  - `username`
  - `email`
  - `password`
  - `password_confirm`

#### POST `/login/`
Connecte un utilisateur
- **Paramètres**:
  - `username`
  - `password`

#### GET `/logout/`
Déconnecte l'utilisateur actuel
- **Authentification requise**: Oui

### Profil

#### GET `/profile/`
Affiche le profil de l'utilisateur
- **Authentification requise**: Oui

### Avis

#### POST `/product/<product_id>/review/`
Ajoute ou met à jour un avis
- **Authentification requise**: Oui
- **Paramètres**:
  - `rating` (1-5)
  - `title`
  - `comment`

## Codes de Statut HTTP

- **200**: Succès
- **301/302**: Redirection
- **400**: Erreur de requête
- **401**: Non authentifié
- **403**: Accès interdit
- **404**: Ressource non trouvée
- **500**: Erreur serveur

## Authentification

La plupart des endpoints nécessitent une authentification via Django Session.

Pour tester les endpoints authentifiés:
1. Se connecter via `/login/`
2. Utiliser les cookies de session dans les requêtes suivantes

## Pagination

Les endpoints de liste utilisent la pagination par 12 articles.

**Format de réponse paginée:**
```
?page=1  # Page 1 (défaut)
?page=2  # Page 2
```

## Filtrage et Tri

### Filtrage par Catégorie
```
/products/category/electronique/
```

### Filtrage par Prix
```
/products/?min_price=50&max_price=500
```

### Recherche
```
/products/?q=laptop
```

### Tri
```
/products/?sort=price           # Prix croissant
/products/?sort=-price          # Prix décroissant
/products/?sort=rating          # Note croissante
/products/?sort=-rating         # Note décroissante
/products/?sort=-created_at     # Plus récent
```

## Exemples de Requêtes

### Ajouter un article au panier

```html
<form method="POST" action="/cart/add/1/">
    {% csrf_token %}
    <input type="hidden" name="quantity" value="1">
    <button type="submit">Ajouter au panier</button>
</form>
```

### Créer une commande

```html
<form method="POST" action="/checkout/">
    {% csrf_token %}
    <input type="radio" name="shipping_address" value="1">
    <input type="radio" name="billing_address" value="1">
    <button type="submit">Passer la commande</button>
</form>
```

### Laisser un avis

```html
<form method="POST" action="/product/1/review/">
    {% csrf_token %}
    <input type="radio" name="rating" value="5">
    <input type="text" name="title">
    <textarea name="comment"></textarea>
    <button type="submit">Soumettre</button>
</form>
```

## Notes

- Les images sont uploadées via le panneau admin
- Les produits se génèrent les slugs automatiquement
- Les stocks se mettent à jour automatiquement
- Les prix sont en EUR (€)

## Future REST API

À l'avenir, une API REST complète sera disponible:
- Endpoints JSON
- Authentification par token
- Versioning de l'API
- Documentation Swagger/OpenAPI
