from django.urls import path

from . import views

urlpatterns = [
    path("inscription/", views.inscription, name="inscription"),
    path("connexion/", views.connexion, name="connexion"),
    path("deconnexion/", views.deconnexion, name="deconnexion"),

    path("utilisateurs/", views.utilisateurs_liste, name="utilisateurs-liste"),
    path("utilisateurs/nouveau/", views.utilisateur_creer, name="utilisateurs-creer"),
    path("utilisateurs/<int:pk>/basculer/", views.utilisateur_basculer_statut, name="utilisateurs-basculer"),
]