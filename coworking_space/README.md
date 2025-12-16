# Coworking Space Module 🏢

## Description
Module de gestion des espaces de coworking pour Odoo 18. Permet de gérer les différents espaces disponibles avec leurs caractéristiques et tarifs.

## Fonctionnalités
- Gestion des espaces de coworking
- Configuration des capacités et équipements
- Gestion des tarifs (horaire, journalier, mensuel)
- Suivi de la disponibilité des espaces
- Catégorisation des espaces (bureau privé, espace partagé, salle de réunion, etc.)
- Dashboard analytique avec graphiques

## Structure des Fichiers

### 📁 Racine du Module
- **`__init__.py`** - Fichier d'initialisation Python, charge le dossier models
- **`__manifest__.py`** - Fichier de configuration du module (métadonnées, dépendances, fichiers à charger)

### 📁 models/ - Modèles de Données
- **`__init__.py`** - Charge tous les fichiers de modèles
- **`space.py`** - Modèle principal `coworking_space.space` (espaces) et `coworking_space.equipment` (équipements)
- **`project_task.py`** - Extension du modèle `project.task` pour lier les tâches de maintenance aux espaces

### 📁 views/ - Interface Utilisateur
- **`actions.xml`** - Définit les actions (ouverture de fenêtres, menus principaux)
- **`coworking_space_views.xml`** - Vues pour les espaces (liste, formulaire, kanban, recherche)
- **`dashboard_views.xml`** - Dashboard avec graphiques et tableaux croisés dynamiques

### 📁 security/ - Sécurité et Droits d'Accès
- **`ir.model.access.csv`** - Droits d'accès par groupe (utilisateurs, administrateurs)

### 📁 data/ - Données de Configuration
- **`product_data.xml`** - Produits/services prédéfinis pour les réservations

## Modèles

### `coworking_space.space`
Gestion des espaces de coworking avec :
- Informations générales (nom, code, type, capacité, surface)
- Équipements (WiFi, projecteur, tableau blanc, TV, climatisation)
- Tarification (horaire, journalier, mensuel)
- Statistiques (réservations, notes, feedbacks)
- Actions (changement de statut, visualisation réservations/tâches)

### `coworking_space.equipment`
Gestion des équipements disponibles (mobilier, électronique, réseau, confort)

## Installation
1. Copier le module dans le dossier des addons
2. Mettre à jour la liste des applications
3. Installer le module "Coworking Space"

## Dépendances
- base
- mail (chatter et activités)
- crm
- project (tâches de maintenance)
- sale
- product
- uom

## Version
- Version Odoo: 18.0
- Version du module: 1.0

## Auteur
Développé pour la gestion d'espaces de coworking CoWorky
