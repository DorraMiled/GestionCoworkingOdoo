# 🏢 CoWorky Platform - Gestion d'Espaces de Coworking

> **Plateforme complète de gestion d'espaces de coworking développée sur Odoo 18**

[![Odoo Version](https://img.shields.io/badge/Odoo-18.0-blue)](https://www.odoo.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-green)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-LGPL--3-orange)](https://www.gnu.org/licenses/lgpl-3.0.html)

---

## 📋 **Vue d'Ensemble du Projet**

**CoWorky Platform** est une solution tout-en-un pour gérer un espace de coworking professionnel. Elle permet de :

- 🏢 Gérer un catalogue d'espaces variés (bureaux, salles de réunion, open spaces)
- 📅 Réserver des espaces en ligne avec calcul automatique des tarifs
- 🔑 Contrôler l'accès via QR Codes sécurisés
- 💰 Facturer et suivre les paiements automatiquement
- 💬 Collecter et gérer les avis clients
- 📊 Analyser les performances avec des dashboards interactifs
- 📧 Intégrer ventes, achats, contacts et calendrier

**Développé par :** Dorramiled  
**Version Odoo :** 18.0  
**Base de données :** PostgreSQL  
**Licence :** LGPL-3

---

## 🎯 **Fonctionnalités Principales**

### ✨ **Gestion Intelligente**
- Catalogue d'espaces avec photos, équipements et tarifs multiples (horaire/journalier/mensuel)
- Validation automatique des disponibilités (évite les conflits de réservation)
- Calcul automatique des prix selon la durée et le type de réservation
- Statuts en temps réel (disponible, occupé, maintenance, réservé)

### 💳 **Facturation Intégrée**
- Génération automatique de commandes de vente lors de la confirmation
- Création de factures directement depuis les réservations
- Suivi du statut de paiement en temps réel (Non payé / Partiellement payé / Payé)
- Support des abonnements, packs d'heures et services additionnels

### 🔐 **Accès Sécurisé**
- Génération automatique de QR Codes uniques par réservation
- Validation de la période de validité (date début/fin)
- Support badge physique ou QR Code
- Révocation d'accès en un clic

### 📊 **Business Intelligence**
- Dashboard avec 6+ graphiques analytiques (pie, bar, line charts)
- Tableaux croisés dynamiques pour analyses approfondies
- KPIs en temps réel (taux d'occupation, CA, satisfaction client)
- Évolution mensuelle des réservations et revenus

### 🌐 **Site Web Public**
- Formulaire de feedback accessible publiquement
- Validation des clients existants (sécurité anti-spam)
- Notation multi-critères (confort, propreté, équipements, etc.)
- Publication automatique des avis validés

---

## 📦 **Architecture Modulaire**

Le projet est divisé en **4 modules Odoo** indépendants mais interconnectés :

### 1️⃣ **coworking_space** 🏢
**Module de base** - Gestion des espaces et équipements

**Modèles :**
- `coworking_space.space` - Espaces de coworking
- `coworking_space.equipment` - Équipements disponibles

**Fonctionnalités :**
- Types d'espaces : Bureau privé, Salle réunion, Open space, Cabine téléphonique
- Configuration des tarifs (horaire, journalier, mensuel)
- Gestion des équipements (WiFi, projecteur, climatisation, etc.)
- Statistiques par espace (réservations, notes, feedbacks)
- Dashboard avec graphiques
- Lien avec tâches de maintenance (module Project)

**Vues :** Liste, Formulaire, Kanban, Recherche, Dashboard

---

### 2️⃣ **booking_management** 📅
**Gestion des réservations** avec workflow complet

**Modèle :**
- `booking_management.booking` - Réservations

**Fonctionnalités :**
- Réservation avec calcul automatique durée et prix
- Types : Horaire, Journalier, Mensuel
- Workflow : Brouillon → Confirmé → En cours → Terminé (ou Annulé)
- Génération automatique de :
  - Commande de vente (Sale Order)
  - Accès sécurisé avec QR Code
  - Événement calendrier
- Validation disponibilité et capacité
- Support produits/services (abonnements, packs)
- Statut de paiement synchronisé avec factures

**Vues :** Liste, Formulaire, Kanban, Calendrier, Recherche

**Dépendances :** coworking_space, sale, calendar, access_control (optionnel)

---

### 3️⃣ **access_control** 🔑
**Contrôle d'accès** sécurisé par QR Code

**Modèle :**
- `access_control.access` - Contrôles d'accès

**Fonctionnalités :**
- Génération automatique de QR Codes uniques
- Code d'accès sécurisé (8 caractères aléatoires)
- Période de validité (date/heure début et fin)
- Types d'accès : QR Code, Badge physique, Les deux
- Statuts calculés automatiquement : Actif, Expiré, Révoqué
- Logs d'utilisation (nombre d'accès, dernière utilisation)
- Révocation d'accès en temps réel

**Vues :** Liste, Formulaire, Kanban, Recherche

**Dépendances :** coworking_space, booking_management (optionnel)

**Bibliothèque requise :** `qrcode[pil]`

---

### 4️⃣ **feedback_system** 💬
**Système de feedbacks** clients avec site web public

**Modèle :**
- `feedback_system.feedback` - Avis clients

**Fonctionnalités :**
- Formulaire web public (`/feedback/submit`)
- Validation client (email doit exister dans contacts)
- Notation multi-critères (1-5 étoiles) :
  - Note globale (obligatoire)
  - Confort, Propreté, Équipements, Bruit, Connectivité (optionnels)
- Commentaires détaillés (positifs, négatifs, suggestions)
- Workflow de modération : Brouillon → Validé → Publié/Archivé
- Affichage public des avis validés
- Mise à jour automatique des notes moyennes des espaces

**Routes Web :**
- `GET /feedback/submit` - Formulaire de soumission
- `POST /feedback/submit/confirm` - Traitement du formulaire
- `GET /feedback/list` - Liste des avis publics

**Vues :** Liste, Formulaire, Kanban, Recherche, Templates Web

**Dépendances :** coworking_space, website

---

## 🛠️ **Technologies Utilisées**

| Technologie | Version | Utilisation |
|-------------|---------|-------------|
| **Odoo** | 18.0 | Framework principal |
| **Python** | 3.10+ | Backend |
| **PostgreSQL** | 14+ | Base de données |
| **XML** | - | Vues et templates |
| **JavaScript** | ES6+ | Interactions web |
| **QWeb** | - | Templates Odoo |
| **qrcode** | 7.4+ | Génération QR Codes |
| **Pillow** | 10.0+ | Traitement d'images |

---

## 📥 **Installation**

### **Prérequis**

```bash
# Vérifier versions
python --version  # Python 3.10+
psql --version    # PostgreSQL 14+
```

### **0. Configuration du Chemin des Modules**

**⚠️ Important : Ajouter le chemin dans odoo.conf**

Avant d'installer les modules, vous devez ajouter le chemin du dossier `odoo_custom_addons` dans le fichier de configuration d'Odoo :

**Fichier : `odoo.conf` (ou `odoo-server.conf`)**

```ini
[options]
addons_path = /chemin/vers/odoo/addons,/chemin/vers/odoo_custom_addons
```



**Après modification :**
1. Sauvegarder le fichier `odoo.conf`
2. Redémarrer le serveur Odoo
3. Apps → Mettre à jour la liste des applications

### **1. Dépendances Python**

```bash
# Installer qrcode pour access_control
pip install qrcode[pil]

# Ou via requirements.txt (recommandé)
pip install -r requirements.txt
```

### **2. Installation des Modules Odoo**

**⚠️ Ordre d'installation (important) :**

```
1. coworking_space      (module de base)
2. booking_management   (dépend de coworking_space)
3. access_control       (dépend de coworking_space)
4. feedback_system      (dépend de coworking_space + website)
```

**Méthode via Interface :**
```
1. Ajouter le chemin dans odoo.conf (voir section ci-dessus)
2. Redémarrer Odoo
3. Apps → Mettre à jour la liste des apps
4. Rechercher "Coworking"
5. Installer dans l'ordre ci-dessus
```

**Méthode via Ligne de Commande :**
```bash
# Installation complète
python odoo-bin -d votre_base -i coworking_space,booking_management,access_control,feedback_system --stop-after-init

# Mise à jour
python odoo-bin -d votre_base -u coworking_space,booking_management,access_control,feedback_system --stop-after-init
```

### **3. Modules Odoo Requis**

Ces modules Odoo doivent être installés (généralement déjà présents) :

- ✅ `base` - Module de base Odoo
- ✅ `mail` - Chatter et messagerie
- ✅ `website` - Site web (pour feedback_system)
- ✅ `sale_management` - Ventes
- ✅ `account` - Comptabilité
- ✅ `calendar` - Calendrier
- ✅ `project` - Gestion de projets (optionnel, pour maintenance)

---

## 🚀 **Utilisation Rapide**

### **Workflow Typique**

```
1️⃣ Créer des Espaces
   Coworking → Espaces → Créer
   
2️⃣ Ajouter un Client
   Contacts → Créer
   
3️⃣ Créer une Réservation
   Coworking → Réservations → Créer
   Sélectionner client + espace + dates
   
4️⃣ Confirmer
   Bouton "Confirmer"
   → Commande créée automatiquement
   → QR Code généré
   → Calendrier mis à jour
   
5️⃣ Facturer
   Ventes → Commande → Créer Facture
   Enregistrer Paiement
   
6️⃣ Client Donne son Avis
   Site Web → /feedback/submit
   
7️⃣ Analyser
   Coworking → Dashboard
```

---

## 📊 **Structure des Données**

```
res.partner (Contacts)
     ↓
booking_management.booking (Réservations)
     ├→ coworking_space.space (Espaces)
     ├→ sale.order (Commandes)
     ├→ account.move (Factures)
     ├→ access_control.access (Accès QR)
     └→ calendar.event (Calendrier)
     
feedback_system.feedback (Feedbacks)
     ├→ res.partner (Client)
     └→ coworking_space.space (Espace évalué)
```

---

## 📁 **Structure du Projet**

```
odoo_custom_addons/
├── README.md                    # Ce fichier
├── requirements.txt             # Dépendances Python
│
├── coworking_space/            # 🏢 Module principal
│   ├── __manifest__.py
│   ├── README.md
│   ├── models/
│   │   ├── space.py           # Espaces et équipements
│   │   └── project_task.py    # Tâches maintenance
│   ├── views/
│   │   ├── actions.xml
│   │   ├── coworking_space_views.xml
│   │   └── dashboard_views.xml
│   ├── security/
│   │   └── ir.model.access.csv
│   └── data/
│       └── product_data.xml
│
├── booking_management/         # 📅 Réservations
│   ├── __manifest__.py
│   ├── README.md
│   ├── models/
│   │   └── booking.py
│   ├── views/
│   │   ├── actions.xml
│   │   └── booking_views.xml
│   ├── security/
│   │   └── ir.model.access.csv
│   └── data/
│       ├── ir_sequence_data.xml
│       └── product_data.xml
│
├── access_control/             # 🔑 Contrôle d'accès
│   ├── __manifest__.py
│   ├── README.md
│   ├── models/
│   │   └── access.py
│   ├── views/
│   │   ├── actions.xml
│   │   └── access_views.xml
│   └── security/
│       └── ir.model.access.csv
│
└── feedback_system/            # 💬 Feedbacks
    ├── __manifest__.py
    ├── README.md
    ├── models/
    │   └── feedback.py
    ├── controllers/
    │   └── main.py            # Routes web
    ├── views/
    │   ├── actions.xml
    │   ├── feedback_views.xml
    │   ├── website_menus.xml
    │   └── website_templates.xml
    └── security/
        └── ir.model.access.csv
```

---

## 🎨 **Captures d'Écran**

### Dashboard Analytique
- 📊 Graphique camembert : Répartition par type
- 📈 Graphique barres : Top 5 espaces réservés
- 📉 Graphique ligne : Évolution CA mensuel
- ⭐ Graphique ligne : Satisfaction client

### Vue Kanban Espaces
- Cartes visuelles avec photos
- Badges de statut colorés
- Statistiques en temps réel

### Formulaire Réservation
- Calculs automatiques
- Workflow visuel
- Boutons smart (Commande, Accès, Calendrier)

---

## 🔒 **Sécurité**

### **Droits d'Accès**

| Groupe | Espaces | Réservations | Accès | Feedbacks |
|--------|---------|--------------|-------|-----------|
| **Utilisateurs** | Lire, Modifier, Créer | Lire, Modifier, Créer | Lire, Modifier, Créer | Lire, Modifier, Créer |
| **Admins** | Tous droits | Tous droits | Tous droits | Tous droits |
| **Portail** | - | Lire (ses réservations), Créer | - | - |
| **Public** | - | - | - | Créer via web |

### **Validation Client Feedback**
Le système vérifie que l'email existe dans `res.partner` avant d'accepter un feedback, empêchant les faux avis.

---

## 📝 **Licence**

Ce projet est sous licence **LGPL-3** (GNU Lesser General Public License v3.0).

Vous êtes libre de :
- ✅ Utiliser commercialement
- ✅ Modifier le code
- ✅ Distribuer
- ✅ Utiliser en privé

Sous conditions de :
- 📋 Divulguer la source
- 📋 Conserver la licence
- 📋 Mentionner les changements

---

## 🤝 **Contribution**

Les contributions sont les bienvenues ! Pour contribuer :

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit vos changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

---

## 📞 **Support**

Pour toute question ou problème :

- 📧 Email : [votre-email@example.com]
- 🐛 Issues : [GitHub Issues]
- 📖 Documentation : Voir README.md de chaque module

---

## 🎯 **Roadmap**

### Version 1.0 (Actuelle) ✅
- [x] Gestion espaces
- [x] Réservations
- [x] QR Codes
- [x] Feedbacks
- [x] Dashboard

### Version 1.1 (Planifiée)
- [ ] Application mobile pour scan QR
- [ ] API REST pour intégrations tierces
- [ ] Réservations récurrentes
- [ ] Multi-sites
- [ ] Notifications push

### Version 2.0 (Future)
- [ ] IA pour optimisation occupation
- [ ] Paiement en ligne intégré
- [ ] Self-check-in/check-out
- [ ] Gestion de parking

---

## 🏆 **Auteur**

**Développé par Dorramiled**

Projet académique - Gestion d'espaces de coworking  
Odoo 18 - 2025

---

## 📚 **Documentation Détaillée**

Pour plus de détails sur chaque module, consultez les README individuels :

- 📘 [coworking_space/README.md](coworking_space/README.md)
- 📗 [booking_management/README.md](booking_management/README.md)
- 📙 [access_control/README.md](access_control/README.md)
- 📕 [feedback_system/README.md](feedback_system/README.md)

---

**⭐ Si ce projet vous plaît, n'hésitez pas à lui donner une étoile !**

**🚀 Happy Coworking with CoWorky Platform!**
