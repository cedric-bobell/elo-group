from rest_framework import viewsets
from .models import Chantier, AffectationMateriel
from .serializers import ChantierSerializer, AffectationMaterielSerializer


class ChantierViewSet(viewsets.ModelViewSet):
    queryset = Chantier.objects.select_related("client", "responsable").all()
    serializer_class = ChantierSerializer
    search_fields = ["code", "nom"]
    filterset_fields = ["statut", "client"]


class AffectationMaterielViewSet(viewsets.ModelViewSet):
    queryset = AffectationMateriel.objects.select_related("chantier", "article").all()
    serializer_class = AffectationMaterielSerializer
    filterset_fields = ["chantier", "article", "statut"]
