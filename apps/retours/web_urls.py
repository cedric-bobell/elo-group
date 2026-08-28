from django.urls import path
from . import pages

urlpatterns = [
    path("retours/", pages.RetourListView.as_view(), name="retours-liste"),
    path("retours/nouveau/", pages.retour_creer, name="retours-creer"),
    path("retours/<int:pk>/", pages.retour_detail, name="retours-detail"),
]
