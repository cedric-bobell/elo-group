# Elo-Group — Gestion de Stock (BTP)

Application Django (interface web + API REST) pour la gestion de stock d'Elo-Group.

## Modules couverts

| Module demandé | Implémenté dans |
|---|---|
| ① Matériels (fiche article) | `apps/articles` |
| ② Achats (bons de commande/réception) | `apps/mouvements` |
| ③ Quantité | `apps/stock` (modèle `Stock`) |
| ④ Niveau de stock / pilotage | `apps/stock` + tableau de bord `apps/core` |
| Suivi des travaux | `apps/chantiers` |
| Entrée/Sortie (BC, BL, BR) | `apps/mouvements` |
| Inventaire | `apps/inventaire` |
| Traçabilité | `apps/mouvements.MouvementStock` (log immuable de tout mouvement) |
| Fournisseurs / Clients | `apps/fournisseurs` |
| Facturation | `apps/facturation` |
| Retours | `apps/retours` |

## Installation

```bash
python -m venv venv
source venv/bin/activate          # Windows : venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env              # renseigner les paramètres PostgreSQL

# Créer au préalable la base PostgreSQL "elo_stock" et son utilisateur.

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Interface web (tableau de bord) : http://127.0.0.1:8000/
- Administration Django (gestion complète) : http://127.0.0.1:8000/admin/
- API REST : http://127.0.0.1:8000/api/v1/
  - `/api/v1/articles/`, `/api/v1/categories/`
  - `/api/v1/fournisseurs/`, `/api/v1/clients/`
  - `/api/v1/depots/`, `/api/v1/stocks/`, `/api/v1/stocks/alertes/`
  - `/api/v1/chantiers/`, `/api/v1/affectations-materiel/`
  - `/api/v1/bons-commande/`, `/api/v1/bons-reception/`, `/api/v1/bons-livraison/`
  - `/api/v1/bons-reception/{id}/valider/` (POST) → valide la réception et met à jour le stock
  - `/api/v1/bons-livraison/{id}/valider/` (POST) → valide la livraison et sort le stock
  - `/api/v1/mouvements-stock/` (lecture seule = traçabilité)
  - `/api/v1/inventaires/`, `/api/v1/inventaires/{id}/valider/`
  - `/api/v1/factures/`
  - `/api/v1/retours/`, `/api/v1/retours/{id}/valider/`

## Logique métier clé

- **Traçabilité** : aucune écriture directe sur `Stock`. Toute variation passe par
  `MouvementStock.enregistrer(...)`, appelée uniquement depuis les méthodes `valider()`
  des bons (réception, livraison), de l'inventaire et des retours. Cela garantit un
  historique complet et cohérent (qui, quoi, quand, combien, avant/après).
- **Niveau de stock** : `Stock.niveau` compare la quantité aux seuils `seuil_min` /
  `seuil_max` définis sur la fiche article (critique / faible / normal / surstock).
- **Suivi des travaux** : `AffectationMateriel` relie un chantier au matériel qui lui
  est affecté ; les livraisons peuvent aussi être rattachées directement à un chantier.

## Prochaines étapes possibles

- Formulaires web (au-delà de l'admin) pour créer/valider les bons directement depuis
  l'interface, avec upload de photo article.
- Génération de PDF pour les bons de commande/livraison et les factures.
- Authentification par rôles (magasinier, chef de chantier, comptable, admin) via des
  groupes Django + permissions par vue.
- Tests unitaires (mouvements de stock, calcul des niveaux, valeurs de factures).
