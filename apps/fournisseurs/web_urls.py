from django.urls import path
from . import pages

urlpatterns = [
    path("fournisseurs/", pages.FournisseurListView.as_view(), name="fournisseurs-liste"),
    path("fournisseurs/nouveau/", pages.FournisseurCreateView.as_view(), name="fournisseurs-creer"),
    path("fournisseurs/<int:pk>/modifier/", pages.FournisseurUpdateView.as_view(), name="fournisseurs-modifier"),

    path("clients/", pages.ClientListView.as_view(), name="clients-liste"),
    path("clients/nouveau/", pages.ClientCreateView.as_view(), name="clients-creer"),
    path("clients/<int:pk>/modifier/", pages.ClientUpdateView.as_view(), name="clients-modifier"),
]
