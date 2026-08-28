from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Retour
from .serializers import RetourSerializer


class RetourViewSet(viewsets.ModelViewSet):
    queryset = Retour.objects.select_related("article", "depot", "chantier").all()
    serializer_class = RetourSerializer
    filterset_fields = ["type_retour", "statut", "depot"]
    search_fields = ["numero", "motif"]

    @action(detail=True, methods=["post"])
    def valider(self, request, pk=None):
        retour = self.get_object()
        retour.valider(utilisateur=request.user)
        return Response(self.get_serializer(retour).data)
