# 📊 DONNÉES DE DÉMONSTRATION - MODULES COWORKING ODOO

Ce dossier contient des fichiers CSV avec des données réalistes pour remplir vos modules Odoo.

## 📁 FICHIERS DISPONIBLES

### 1️⃣ **contacts.csv** (26 contacts)
- 10 entreprises (sociétés de coworking, startups, etc.)
- 15 contacts individuels (freelances, entrepreneurs)
- 1 contact staff interne
- **Champs**: nom, email, téléphone, mobile, adresse, ville, code postal, pays, site web, TVA

### 2️⃣ **employees.csv** (15 employés)
- Direction, IT, Commercial, Opérations, Marketing, Finance, RH, Sécurité, Accueil
- **Champs**: nom, email, téléphone, mobile, poste, département, lieu de travail

### 3️⃣ **spaces.csv** (25 espaces)
- 7 bureaux privés (capacité 2-10 personnes)
- 6 salles de réunion (6-15 personnes)
- 4 open spaces (15-30 postes)
- 2 salles de conférence (50-80 personnes)
- 2 studios créatifs
- 2 cabines téléphone
- 2 salles de formation
- Plus: terrasse rooftop, lounge, startup pack
- **Champs**: nom, type, capacité, prix/heure, description, étage, équipements, disponibilité

### 4️⃣ **products.csv** (30 produits/services)
- 4 abonnements mensuels (Flexible, Privé, Équipe, Premium)
- 4 packs d'heures (10h, 20h, 50h, 100h)
- 22 services additionnels (domiciliation, salles, secrétariat, impression, etc.)
- **Prix en Dinars Tunisiens (TND)**
- **Champs**: nom, type, prix vente, prix coût, catégorie, description, unité

### 5️⃣ **bookings.csv** (43 réservations)
- 12 réservations confirmées (à venir)
- 15 réservations terminées (avec feedbacks possibles)
- 8 réservations brouillon (à traiter)
- 8 abonnements mensuels actifs
- Mix de réservations horaires, journalières et mensuelles
- **Champs**: client, espace, dates, heures, type, produit, état, participants, demandes spéciales

### 6️⃣ **crm_opportunities.csv** (25 opportunités)
- Revenus attendus de 2 400 TND à 45 000 TND
- Différents stades: lead, qualified, proposition, won
- Priorités variables (0-3)
- **Champs**: client, nom opportunité, revenu, probabilité, stade, description, priorité

### 7️⃣ **projects.csv** (15 projets)
- Projets de maintenance, événements, développement
- Liés aux clients ou internes
- **Champs**: nom projet, client, description

### 8️⃣ **access_controls.csv** (30 contrôles d'accès)
- Accès QR code, badge, biométrique
- États: actifs, expirés, révoqués
- Liés aux réservations et abonnements
- **Champs**: client, espace, type accès, dates validité, état, notes

### 9️⃣ **feedbacks.csv** (30 retours clients)
- Notes de 3 à 5 étoiles
- Commentaires détaillés et réalistes
- Liés aux réservations terminées
- **Champs**: référence réservation, note, commentaires

---

## 🚀 COMMENT IMPORTER LES DONNÉES

### **Méthode 1: Import Manuel via Interface Odoo**

1. **Aller dans chaque module** (Contacts, Employés, Coworking, etc.)
2. Cliquer sur **Favoris → Importer les enregistrements**
3. **Charger le fichier CSV** correspondant
4. **Mapper les colonnes** (Odoo fait souvent automatiquement)
5. Cliquer sur **Tester** puis **Importer**

### **Méthode 2: Script Python d'import automatique**

Créer un script Python qui utilise XML-RPC pour importer toutes les données automatiquement.

---

## 📋 ORDRE D'IMPORT RECOMMANDÉ

Pour respecter les dépendances entre modules, importez dans cet ordre:

1. ✅ **contacts.csv** → Contacts (base pour tout)
2. ✅ **employees.csv** → Employés
3. ✅ **spaces.csv** → Espaces de Coworking
4. ✅ **products.csv** → Produits (via Ventes)
5. ✅ **crm_opportunities.csv** → Opportunités CRM
6. ✅ **projects.csv** → Projets
7. ✅ **bookings.csv** → Réservations
8. ✅ **access_controls.csv** → Contrôles d'Accès
9. ✅ **feedbacks.csv** → Feedbacks

---

## ⚠️ NOTES IMPORTANTES

### **Références entre fichiers**
- Les CSV utilisent des **références** (contact_1, space_5, etc.)
- Lors de l'import via Odoo, il faut parfois **remplacer par les IDs réels**
- Ou utiliser l'option **"Identifiant Externe"** d'Odoo

### **Adaptation des données**
- Les **dates** sont relatives à décembre 2025 - **ajustez selon vos besoins**
- Les **prix** sont en **Dinars Tunisiens (TND)** - modifiez si nécessaire
- Les **numéros de téléphone** utilisent l'indicatif tunisien (+216)

### **États des réservations**
- **draft** = Brouillon (à confirmer)
- **confirmed** = Confirmée (active)
- **done** = Terminée (peut recevoir feedback)
- **cancel** = Annulée

### **États des contrôles d'accès**
- **active** = Actif (accès valide)
- **expired** = Expiré (date dépassée)
- **revoked** = Révoqué (accès annulé)
- **draft** = Brouillon (non activé)

---

## 🎯 STATISTIQUES DES DONNÉES

| Module | Nombre d'enregistrements |
|--------|-------------------------|
| Contacts | 26 (10 entreprises + 15 individuels + 1 staff) |
| Employés | 15 |
| Espaces | 25 |
| Produits | 30 |
| Réservations | 43 |
| Opportunités CRM | 25 |
| Projets | 15 |
| Contrôles d'Accès | 30 |
| Feedbacks | 30 |
| **TOTAL** | **239 enregistrements** |

---

## 💡 SCÉNARIOS DE TEST INCLUS

### **Scénario 1: Cycle complet réservation**
- Client crée réservation → Confirmée → Accès généré → Terminée → Feedback

### **Scénario 2: Abonnement mensuel**
- Entreprise souscrit abonnement → Accès permanent → Utilisation régulière

### **Scénario 3: Pipeline CRM**
- Lead → Qualification → Proposition → Gagné → Réservation créée

### **Scénario 4: Gestion événements**
- Réservation salle conférence → Multi-participants → Feedback collectif

---

## 🔧 PERSONNALISATION

Vous pouvez facilement:
- **Ajouter des lignes** aux CSV existants
- **Modifier les prix** selon votre marché
- **Adapter les dates** à votre calendrier
- **Traduire les commentaires** dans d'autres langues
- **Créer de nouveaux espaces** avec vos caractéristiques

---

## 📞 SUPPORT

En cas de problème d'import:
1. Vérifier que tous les **modules sont installés**
2. Vérifier l'**ordre d'import** (dépendances)
3. Utiliser l'option **"Test"** avant import définitif
4. Consulter les **logs Odoo** en cas d'erreur

---

**Bonne utilisation ! 🚀**
