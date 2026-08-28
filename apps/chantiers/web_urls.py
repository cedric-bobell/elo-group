from django.urls import path
from . import pages

urlpatterns = [
    path("chantiers/", pages.ChantierListView.as_view(), name="chantiers-liste"),
    path("chantiers/nouveau/", pages.ChantierCreateView.as_view(), name="chantiers-creer"),
    path("chantiers/<int:pk>/", pages.chantier_detail, name="chantiers-detail"),
    path("chantiers/<int:pk>/modifier/", pages.ChantierUpdateView.as_view(), name="chantiers-modifier"),
]
