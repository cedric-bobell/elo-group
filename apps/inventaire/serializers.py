from rest_framework import serializers
from .models import Inventaire, LigneInventaire


class LigneInventaireSerializer(serializers.ModelSerializer):
    ecart = serializers.ReadOnlyField()

    class Meta:
        model = LigneInventaire
        fields = "__all__"


class InventaireSerializer(serializers.ModelSerializer):
    lignes = LigneInventaireSerializer(many=True, read_only=True)

    class Meta:
        model = Inventaire
        fields = "__all__"
