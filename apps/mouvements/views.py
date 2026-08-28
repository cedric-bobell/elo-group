from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import (
    BonCommande, BonReception, BonLivraison, MouvementStock,
)
from .serializers import (
    BonCommandeSerializer, BonReceptionSerializer, BonLivraisonSerializer, MouvementStockSerializer,
)


class BonCommandeViewSet(viewsets.ModelViewSet):
    queryset = BonCommande.objects.select_related("fournisseur", "chantier").prefetch_related("lignes").all()
    serializer_class = BonCommandeSerializer
    filterset_fields = ["statut", "fournisseur"]
    search_fields = ["numero"]


class BonReceptionViewSet(viewsets.ModelViewSet):
    queryset = BonReception.objects.select_related("fournisseur", "depot").prefetch_related("lignes").all()
    serializer_class = BonReceptionSerializer
    filterset_fields = ["statut", "depot"]
    search_fields = ["numero"]

    @action(detail=True, methods=["post"])
    def valider(self, request, pk=None):
        reception = self.get_object()
        reception.valider(utilisateur=request.user)
        return Response(self.get_serializer(reception).data)


class BonLivraisonViewSet(viewsets.ModelViewSet):
    queryset = BonLivraison.objects.select_related("client", "chantier", "depot").prefetch_related("lignes").all()
    serializer_class = BonLivraisonSerializer
    filterset_fields = ["statut", "depot", "chantier"]
    search_fields = ["numero"]

    @action(detail=True, methods=["post"])
    def valider(self, request, pk=None):
        livraison = self.get_object()
        livraison.valider(utilisateur=request.user)
        return Response(self.get_serializer(livraison).data)


class MouvementStockViewSet(viewsets.ReadOnlyModelViewSet):
    """Lecture seule : la traçabilité s'écrit uniquement via les bons validés."""
    queryset = MouvementStock.objects.select_related("article", "depot", "chantier", "utilisateur").all()
    serializer_class = MouvementStockSerializer
    filterset_fields = ["article", "depot", "type_mouvement", "chantier"]
