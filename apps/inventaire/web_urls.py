from django.urls import path
from . import pages

urlpatterns = [
    path("inventaires/", pages.InventaireListView.as_view(), name="inventaire-liste"),
    path("inventaires/nouveau/", pages.inventaire_creer, name="inventaire-creer"),
    path("inventaires/<int:pk>/", pages.inventaire_detail, name="inventaire_detail"),
    path("inventaires/<int:pk>/", pages.inventaire_detail, name="inventaire-detail"),
    path("inventaires/<int:pk>/valider/", pages.inventaire_valide, name="inventaire_valide"),
]
