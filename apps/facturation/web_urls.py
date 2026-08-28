from django.urls import path
from . import pages

urlpatterns = [
    path("facturation/", pages.FactureListView.as_view(), name="facturation-liste"),
    path("facturation/nouvelle/", pages.facture_creer, name="facturation-creer"),
    path("facturation/<int:pk>/", pages.facture_detail, name="facturation-detail"),
    path("facturation/<int:pk>/pdf/", pages.facture_pdf, name="facturation-pdf"),
]
