from rest_framework import viewsets
from .models import Categorie, Article
from .serializers import CategorieSerializer, ArticleSerializer


class CategorieViewSet(viewsets.ModelViewSet):
    queryset = Categorie.objects.all()
    serializer_class = CategorieSerializer
    search_fields = ["nom"]


class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.select_related("categorie", "fournisseur_principal").all()
    serializer_class = ArticleSerializer
    search_fields = ["reference", "designation"]
    filterset_fields = ["categorie", "actif", "unite_mesure"]
    ordering_fields = ["designation", "prix_achat", "prix_vente"]
