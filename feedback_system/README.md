# Feedback System Module 💬

## Description
Module de gestion des avis et feedbacks clients pour Odoo 18. Permet aux clients de donner leur avis sur les espaces de coworking via un formulaire web public avec validation des clients.

## Fonctionnalités
- Formulaire web public pour soumettre des avis
- Système de notation multi-critères (1-5 étoiles)
- Validation des clients existants (contrôle email)
- Gestion des états (brouillon, validé, publié, archivé)
- Affichage public des avis validés
- Modération des commentaires
- Statistiques et analyses des feedbacks

## Structure des Fichiers

### 📁 Racine du Module
- **`__init__.py`** - Fichier d'initialisation Python, charge models et controllers
- **`__manifest__.py`** - Configuration du module (dépendances, sécurité, vues, templates web)

### 📁 models/ - Modèles de Données
- **`__init__.py`** - Charge le fichier feedback.py
- **`feedback.py`** - Modèle principal `feedback_system.feedback` :
  - Gestion des feedbacks clients
  - Notation multi-critères (global, confort, propreté, équipements, bruit, connectivité)
  - Commentaires (général, points positifs/négatifs, suggestions)
  - Workflow de validation (brouillon → validé → publié/archivé)
  - Calcul automatique de la note moyenne

### 📁 controllers/ - Contrôleurs Web
- **`__init__.py`** - Charge le fichier main.py
- **`main.py`** - Contrôleur HTTP pour le site web public :
  - Route `/feedback/submit` : Affichage du formulaire
  - Route `/feedback/submit/confirm` : Traitement et validation du formulaire
  - Route `/feedback/list` : Affichage des avis publics
  - **Validation client** : Vérifie que l'email existe dans les contacts
  - Message d'erreur si client non trouvé

### 📁 views/ - Interface Utilisateur Backend
- **`actions.xml`** - Actions et menus pour accéder aux feedbacks dans le backend
- **`feedback_views.xml`** - Vues backend :
  - Vue liste (avec notes et statuts)
  - Vue formulaire (détails complets du feedback)
  - Vue kanban (par statut)
  - Vue recherche (filtres par note, statut, espace)
- **`website_menus.xml`** - Menus du site web public
- **`website_templates.xml`** - Templates web :
  - Formulaire de soumission public
  - Page de remerciement
  - Page d'erreur (client non trouvé)
  - Liste des avis publics

### 📁 security/ - Sécurité et Droits d'Accès
- **`ir.model.access.csv`** - Droits d'accès :
  - Utilisateurs internes : lire, modifier, créer (pas supprimer)
  - Administrateurs : tous les droits
  - Public : accès via contrôleur web (pas ACL direct)

## Modèles

### `feedback_system.feedback`
Gestion complète des feedbacks avec :
- **Client et espace** : Client (partner_id), espace évalué (space_id)
- **Notes (1-5 étoiles)** :
  - Note globale (obligatoire)
  - Confort, propreté, équipements, niveau sonore, connectivité (optionnels)
- **Commentaires** :
  - Commentaire général
  - Points positifs
  - Points négatifs
  - Suggestions d'amélioration
- **Workflow** : Brouillon → Validé → Publié/Archivé
- **Options** : Marquer comme public, recommandé, signalé

### Critères de Notation
- **Note globale** (obligatoire) : Appréciation générale
- **Confort** (optionnel) : Qualité des sièges, ergonomie
- **Propreté** (optionnel) : Hygiène de l'espace
- **Équipements** (optionnel) : Qualité du matériel
- **Niveau sonore** (optionnel) : Calme de l'environnement
- **Connectivité** (optionnel) : Qualité WiFi et réseau

## Routes Web

### `/feedback/submit`
- **Méthode** : GET
- **Accès** : Public
- **Fonction** : Affiche le formulaire de soumission d'avis
- **Template** : `feedback_system.feedback_submit_template`

### `/feedback/submit/confirm`
- **Méthode** : POST
- **Accès** : Public
- **Fonction** : Traite le formulaire soumis
- **Validation** : Vérifie que l'email existe dans res.partner
- **Erreur** : Affiche message si client non trouvé
- **Succès** : Crée le feedback et affiche page de remerciement

### `/feedback/list`
- **Méthode** : GET
- **Accès** : Public
- **Fonction** : Affiche la liste des avis publics validés
- **Template** : `feedback_system.feedback_list_template`

## Sécurité et Validation

### Validation Client
Le système vérifie que l'email du client existe dans la base de contacts Odoo :
```python
partner = request.env['res.partner'].sudo().search([('email', '=', partner_email)])
if not partner:
    return error_message  # "Vous n'êtes pas client de CoWorky"
```

**Avantages :**
- ✅ Évite les faux avis
- ✅ Garantit que seuls les vrais clients donnent leur avis
- ✅ Traçabilité complète

### Protection
- CSRF désactivé pour l'accès public (`csrf=False`)
- Validation des données côté serveur
- Modération des contenus avant publication

## Workflow des Feedbacks

```
Soumission Web (Brouillon)
         ↓
    Validation (Employé)
         ↓
    Validé → Publié (visible sur site)
         ↓
    Archivé (si obsolète)
```

## Installation
1. Copier le module dans le dossier des addons
2. Mettre à jour la liste des applications
3. Installer le module "Feedback System"
4. Accéder au site web : `/feedback/submit`

## Dépendances
- base
- mail (chatter et activités)
- website (templates et contrôleurs web)
- coworking_space (espaces évalués)

## Configuration
Le système vérifie automatiquement que l'email du client existe dans les contacts Odoo avant d'accepter un feedback. Message d'erreur personnalisé affiché si email non trouvé.

## Version
- Version Odoo: 18.0
- Version du module: 1.0

## Auteur
Développé pour la gestion des feedbacks CoWorky
