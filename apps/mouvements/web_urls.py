from django.urls import path
from . import pages

urlpatterns = [
    # Achats
    path("achats/", pages.BonCommandeListView.as_view(), name="commandes-liste"),
    path("achats/nouveau/", pages.bon_commande_creer, name="commandes-creer"),
    path("achats/<int:pk>/", pages.bon_commande_detail, name="commandes-detail"),

    # Réceptions (entrées)
    path("receptions/", pages.BonReceptionListView.as_view(), name="receptions-liste"),
    path("receptions/nouveau/", pages.bon_reception_creer, name="receptions-creer"),
    path("receptions/<int:pk>/", pages.bon_reception_detail, name="receptions-detail"),

    # Livraisons (sorties)
    path("livraisons/", pages.BonLivraisonListView.as_view(), name="livraisons-liste"),
    path("livraisons/nouveau/", pages.bon_livraison_creer, name="livraisons-creer"),
    path("livraisons/<int:pk>/", pages.bon_livraison_detail, name="livraisons-detail"),

    # Traçabilité
    path("tracabilite/", pages.MouvementStockListView.as_view(), name="tracabilite-liste"),
]
