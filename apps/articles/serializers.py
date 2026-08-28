from rest_framework import serializers
from .models import Categorie, Article


class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = "__all__"


class ArticleSerializer(serializers.ModelSerializer):
    quantite_totale = serializers.SerializerMethodField()
    niveau_global = serializers.SerializerMethodField()

    class Meta:
        model = Article
        fields = "__all__"

    def get_quantite_totale(self, obj):
        return obj.quantite_totale()

    def get_niveau_global(self, obj):
        return obj.niveau_global()
