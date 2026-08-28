from rest_framework import serializers
from .models import (
    BonCommande, LigneBonCommande, BonReception, LigneBonReception,
    BonLivraison, LigneBonLivraison, MouvementStock,
)


class LigneBonCommandeSerializer(serializers.ModelSerializer):
    class Meta:
        model = LigneBonCommande
        fields = "__all__"


class BonCommandeSerializer(serializers.ModelSerializer):
    lignes = LigneBonCommandeSerializer(many=True, read_only=True)
    total_ht = serializers.SerializerMethodField()

    class Meta:
        model = BonCommande
        fields = "__all__"

    def get_total_ht(self, obj):
        return obj.total_ht()


class LigneBonReceptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = LigneBonReception
        fields = "__all__"


class BonReceptionSerializer(serializers.ModelSerializer):
    lignes = LigneBonReceptionSerializer(many=True, read_only=True)

    class Meta:
        model = BonReception
        fields = "__all__"


class LigneBonLivraisonSerializer(serializers.ModelSerializer):
    class Meta:
        model = LigneBonLivraison
        fields = "__all__"


class BonLivraisonSerializer(serializers.ModelSerializer):
    lignes = LigneBonLivraisonSerializer(many=True, read_only=True)

    class Meta:
        model = BonLivraison
        fields = "__all__"


class MouvementStockSerializer(serializers.ModelSerializer):
    class Meta:
        model = MouvementStock
        fields = "__all__"
        read_only_fields = fields
