from django.urls import path
from . import views

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("recherche/", views.recherche_globale, name="recherche-globale"),
]