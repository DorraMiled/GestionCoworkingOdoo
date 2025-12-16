# 📌 INSTRUCTIONS IMPORT BOOKINGS

## ⚠️ PROBLÈME

Le fichier `bookings.csv` utilise des **références** (`contact_11`, `space_1`, `prod_10`) qui ne correspondent pas aux IDs dans votre base Odoo.

## ✅ SOLUTION 1 : IMPORT MANUEL (Recommandé)

Au lieu d'utiliser le CSV, **créez les réservations directement** dans Odoo :

1. **Aller dans** : Coworking → Réservations → Créer
2. **Remplir manuellement** 5-10 réservations test avec :
   - Client (choisir dans la liste)
   - Espace (choisir dans la liste)  
   - Dates et heures
   - Type : Horaire / Journalier / Mensuel
   - Produit (optionnel - choisir abonnement ou pack)
   - État : Brouillon / Confirmé / Terminé

**Exemples rapides** :
- Réservation 1 : Client = Amine Ben Salah, Espace = Bureau Privé Alpha, Demain 9h-17h, Confirmé
- Réservation 2 : Client = Sarra Miled, Espace = Salle de Réunion Mercury, Après-demain 14h-16h, Confirmé
- Réservation 3 : Client = Mohamed Trabelsi, Espace = Open Space Nord, Aujourd'hui 8h-12h, Terminé

## ✅ SOLUTION 2 : CSV SIMPLIFIÉ

Créez un fichier CSV simplifié avec les **noms** au lieu des références :

```csv
partner_id/name,space_id/name,start_datetime,end_datetime,booking_type,state
Amine Ben Salah,Bureau Privé Alpha,2025-12-09 09:00:00,2025-12-09 17:00:00,hourly,confirmed
Sarra Miled,Salle de Réunion Mercury,2025-12-10 14:00:00,2025-12-10 16:00:00,hourly,confirmed
Mohamed Trabelsi,Open Space Nord,2025-12-11 08:00:00,2025-12-11 12:00:00,hourly,done
```

**Format des dates** : `AAAA-MM-JJ HH:MM:SS`

**Lors de l'import** :
1. Mapper `partner_id/name` → Client
2. Mapper `space_id/name` → Espace réservé
3. Les noms doivent **correspondre exactement** aux noms dans votre base

## ✅ SOLUTION 3 : UTILISER LES ID EXTERNES (Avancé)

Si vous avez importé les contacts et espaces avec leurs IDs externes :

```csv
partner_id/id,space_id/id,start_datetime,end_datetime,booking_type,state
contact_11,space_1,2025-12-09 09:00:00,2025-12-09 17:00:00,hourly,confirmed
```

**Conditions** :
- Les contacts doivent avoir été importés avec `id` = contact_11, contact_12, etc.
- Les espaces doivent avoir été importés avec `id` = space_1, space_2, etc.

## 🎯 RECOMMANDATION

**Pour tester rapidement** : Créez **5-10 réservations manuellement** dans Odoo.

**Avantages** :
✅ Pas d'erreur d'import
✅ Vous contrôlez les données
✅ Vous testez l'interface réelle
✅ Plus rapide que de corriger le CSV

## 📝 EXEMPLE DE RÉSERVATIONS À CRÉER

| Client | Espace | Date | Heures | Type | État |
|--------|--------|------|--------|------|------|
| Amine Ben Salah | Bureau Privé Alpha | 09/12/2025 | 09:00-17:00 | Horaire | Confirmé |
| Sarra Miled | Salle Réunion Mercury | 10/12/2025 | 14:00-16:00 | Horaire | Confirmé |
| Mohamed Trabelsi | Open Space Nord | 11/12/2025 | 08:00-12:00 | Horaire | Terminé |
| Leila Gharbi | Bureau Privé Beta | 12/12/2025 | 10:00-18:00 | Horaire | Confirmé |
| Youssef Nasri | Salle Réunion Venus | 13/12/2025 | 09:00-11:00 | Horaire | Confirmé |
| TechHub SARL | Bureau Privé Delta | 01/12/2025 | - | Mensuel | Confirmé |
| Digital Office | Studio Créatif A | 01/12/2025 | - | Mensuel | Confirmé |
| StartupLab Tunisia | Open Space Est | 01/12/2025 | - | Mensuel | Confirmé |

Cela vous donnera un bon échantillon pour tester tous les scénarios ! 🚀
