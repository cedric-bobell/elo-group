from rest_framework import viewsets
from .models import Facture
from .serializers import FactureSerializer


class FactureViewSet(viewsets.ModelViewSet):
    queryset = Facture.objects.select_related("client", "chantier").prefetch_related("lignes").all()
    serializer_class = FactureSerializer
    filterset_fields = ["statut", "client", "chantier"]
    search_fields = ["numero"]
