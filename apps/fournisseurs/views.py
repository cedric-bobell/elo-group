from rest_framework import viewsets
from .models import Fournisseur, Client
from .serializers import FournisseurSerializer, ClientSerializer


class FournisseurViewSet(viewsets.ModelViewSet):
    queryset = Fournisseur.objects.all()
    serializer_class = FournisseurSerializer
    search_fields = ["nom", "email", "telephone", "ville"]
    filterset_fields = ["actif", "ville"]
    ordering_fields = ["nom", "date_creation"]


class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer
    search_fields = ["nom", "email", "telephone"]
    filterset_fields = ["actif", "type_client"]
    ordering_fields = ["nom", "date_creation"]
