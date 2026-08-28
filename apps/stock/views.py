from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Depot, Stock
from .serializers import DepotSerializer, StockSerializer


class DepotViewSet(viewsets.ModelViewSet):
    queryset = Depot.objects.all()
    serializer_class = DepotSerializer
    search_fields = ["nom"]


class StockViewSet(viewsets.ModelViewSet):
    """Pilotage des stocks : liste, filtre par dépôt/article, alertes de niveau."""
    queryset = Stock.objects.select_related("article", "depot").all()
    serializer_class = StockSerializer
    filterset_fields = ["depot", "article"]
    search_fields = ["article__designation", "article__reference"]

    @action(detail=False, methods=["get"])
    def alertes(self, request):
        """Renvoie les lignes de stock au niveau critique ou faible."""
        qs = self.get_queryset()
        alertes = [s for s in qs if s.niveau in ("critique", "faible")]
        serializer = self.get_serializer(alertes, many=True)
        return Response(serializer.data)
