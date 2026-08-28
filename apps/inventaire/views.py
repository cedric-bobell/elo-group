from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import redirect
from .models import Inventaire
from .serializers import InventaireSerializer


class InventaireViewSet(viewsets.ModelViewSet):
    queryset = Inventaire.objects.select_related("depot").prefetch_related("lignes").all()
    serializer_class = InventaireSerializer
    filterset_fields = ["statut", "depot"]
    search_fields = ["numero"]

    @action(detail=True, methods=["post"])
    def valider(self, request, pk=None):
        inventaire = self.get_object()
        if inventaire.statut != "valide":
            inventaire.valider(utilisateur=request.user)
        if request.accepted_renderer.format == "html":
            return redirect("inventaire_detail", pk=inventaire.pk)
        return Response(self.get_serializer(inventaire).data)
