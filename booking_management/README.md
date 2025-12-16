# Booking Management Module 📅

## Description
Module de gestion des réservations d'espaces de coworking pour Odoo 18. Permet aux clients de réserver des espaces et de gérer leurs réservations.

## Fonctionnalités
- Création et gestion des réservations
- Calcul automatique des tarifs selon la durée
- Validation des disponibilités (évite les conflits de réservation)
- Gestion des états de réservation (brouillon, confirmé, en cours, terminé, annulé)
- Génération automatique de commandes de vente
- Création automatique de contrôles d'accès
- Synchronisation avec le calendrier Odoo
- Historique des réservations par client

## Structure des Fichiers

### 📁 Racine du Module
- **`__init__.py`** - Fichier d'initialisation Python, charge models
- **`__manifest__.py`** - Configuration du module (dépendances, données, vues)

### 📁 models/ - Modèles de Données
- **`__init__.py`** - Charge le fichier booking.py
- **`booking.py`** - Modèle principal `booking_management.booking` avec toute la logique métier :
  - Champs de réservation (dates, durées, tarifs, statuts)
  - Calculs automatiques (durée, prix unitaire, prix total)
  - Contraintes de validation (disponibilité, capacité, dates)
  - Méthodes d'action (confirmer, démarrer, terminer, annuler)
  - Génération automatique (commande vente, accès, événement calendrier)

### 📁 views/ - Interface Utilisateur
- **`actions.xml`** - Actions et menus pour accéder aux réservations
- **`booking_views.xml`** - Vues complètes :
  - Vue liste (avec code couleur selon statut)
  - Vue formulaire (avec workflow et boutons d'action)
  - Vue kanban (cartes visuelles par statut)
  - Vue calendrier (planning des réservations)
  - Vue recherche (filtres et regroupements)

### 📁 security/ - Sécurité et Droits d'Accès
- **`ir.model.access.csv`** - Droits d'accès :
  - Utilisateurs internes : lire, modifier, créer (pas supprimer)
  - Administrateurs : tous les droits
  - Utilisateurs portail : lire leurs réservations et créer (pas modifier/supprimer)

### 📁 data/ - Données de Configuration
- **`ir_sequence_data.xml`** - Séquence pour générer automatiquement les références (BOOK/2025/0001)
- **`product_data.xml`** - Produit "Service de Réservation" par défaut

## Modèles

### `booking_management.booking`
Gestion complète des réservations avec :
- **Informations client** : Client, responsable
- **Espace et dates** : Espace réservé, dates/heures début/fin, durée
- **Type de réservation** : Horaire, journalier, mensuel
- **Tarification** : Prix unitaire et total (calculés automatiquement)
- **Workflow** : Brouillon → Confirmé → En cours → Terminé (ou Annulé)
- **Intégrations** : Commande de vente, facture, contrôle d'accès, événement calendrier
- **Validations** : Vérification disponibilité, capacité, dates cohérentes

## Workflows

### Cycle de Vie d'une Réservation
```
Brouillon → Confirmé → En cours → Terminé
                ↓
            Annulé
```

### Actions Automatiques à la Confirmation
1. ✅ Vérification de la disponibilité de l'espace
2. 📝 Création de la commande de vente
3. 🔑 Génération du contrôle d'accès (QR Code)
4. ⚡ Activation automatique de l'accès
5. 📅 Création de l'événement calendrier

## Installation
1. Copier le module dans le dossier des addons
2. Mettre à jour la liste des applications
3. Installer le module "Booking Management"

## Dépendances
- base
- mail (chatter et activités)
- coworking_space (module principal)
- sale (commandes de vente)
- calendar (événements calendrier)
- access_control (génération accès - optionnel)

## Version
- Version Odoo: 18.0
- Version du module: 1.0

## Auteur
Développé pour la gestion des réservations CoWorky
