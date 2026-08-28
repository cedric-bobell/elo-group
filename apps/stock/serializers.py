from rest_framework import serializers
from .models import Depot, Stock


class DepotSerializer(serializers.ModelSerializer):
    class Meta:
        model = Depot
        fields = "__all__"


class StockSerializer(serializers.ModelSerializer):
    article_designation = serializers.CharField(source="article.designation", read_only=True)
    depot_nom = serializers.CharField(source="depot.nom", read_only=True)
    niveau = serializers.CharField(read_only=True)

    class Meta:
        model = Stock
        fields = [
            "id", "article", "article_designation", "depot", "depot_nom",
            "quantite", "niveau", "date_maj",
        ]
