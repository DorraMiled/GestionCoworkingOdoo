# Access Control Module 🔑

## Description
Module de contrôle d'accès pour les espaces de coworking dans Odoo 18. Gère les droits d'accès avec génération de QR Codes et validation des périodes de validité.

## Fonctionnalités
- Génération automatique de QR Codes pour l'accès
- Gestion des périodes de validité (date début/fin)
- Activation/désactivation des accès
- Révocation d'accès
- Statistiques d'utilisation
- Historique des accès par client et par espace

## Structure des Fichiers

### 📁 Racine du Module
- **`__init__.py`** - Fichier d'initialisation Python, charge models et wizard
- **`__manifest__.py`** - Configuration du module (dépendances, sécurité, vues)

### 📁 models/ - Modèles de Données
- **`__init__.py`** - Charge le fichier access.py
- **`access.py`** - Modèle principal `access_control.access` :
  - Gestion des accès aux espaces
  - Génération de QR Codes uniques
  - Validation des périodes de validité
  - Statuts (actif, expiré, révoqué)
  - Méthodes d'action (activer, désactiver, révoquer)
  - Calcul automatique du statut

### 📁 views/ - Interface Utilisateur
- **`actions.xml`** - Actions et menus pour accéder aux contrôles d'accès
- **`access_views.xml`** - Vues complètes :
  - Vue liste (avec code couleur selon statut)
  - Vue formulaire (affichage QR Code, informations accès)
  - Vue kanban (cartes par statut)
  - Vue recherche (filtres par statut, espace, client)

### 📁 security/ - Sécurité et Droits d'Accès
- **`ir.model.access.csv`** - Droits d'accès :
  - Utilisateurs internes : lire, modifier, créer (pas supprimer)
  - Administrateurs : tous les droits

### 📁 wizard/ - Assistants
- Dossier pour les wizards/assistants (actuellement vide, peut contenir des assistants de génération groupée d'accès)

## Modèles

### `access_control.access`
Gestion des contrôles d'accès avec :
- **Informations de base** : Nom, client, espace
- **Périodes de validité** : Date/heure de début et fin
- **QR Code** : Généré automatiquement avec code unique
- **Statut** : Actif, expiré, révoqué (calculé automatiquement)
- **Statistiques** : Nombre d'utilisations, dernière utilisation
- **Réservation liée** : Lien avec la réservation (optionnel)

### Champs Principaux
- `name` : Nom de l'accès
- `partner_id` : Client ayant l'accès
- `space_id` : Espace accessible
- `valid_from` : Date/heure de début de validité
- `valid_until` : Date/heure de fin de validité
- `qr_code` : Image du QR Code généré
- `access_code` : Code unique encodé dans le QR
- `state` : Statut (actif/expiré/révoqué)
- `is_active` : Booléen d'activation manuelle

## Fonctionnement

### Génération d'Accès
1. Création manuelle ou automatique (via réservation)
2. Génération automatique du QR Code unique
3. Définition de la période de validité
4. Activation de l'accès

### Validation d'Accès
1. Scan du QR Code
2. Vérification du code unique
3. Vérification de la période de validité
4. Vérification du statut (actif/révoqué)
5. Enregistrement de l'utilisation

### Statuts
- **Actif** : Accès valide et utilisable
- **Expiré** : Date de fin dépassée
- **Révoqué** : Accès annulé manuellement

## Installation
1. Copier le module dans le dossier des addons
2. Mettre à jour la liste des applications
3. Installer le module "Access Control"
4. Nécessite la bibliothèque Python `qrcode` : `pip install qrcode[pil]`

## Dépendances
- base
- mail (chatter et activités)
- coworking_space (espaces)
- booking_management (réservations - optionnel)

## Version
- Version Odoo: 18.0
- Version du module: 1.0

## Auteur
Développé pour le contrôle d'accès CoWorky
