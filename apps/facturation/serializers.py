from rest_framework import serializers
from .models import Facture, LigneFacture


class LigneFactureSerializer(serializers.ModelSerializer):
    montant = serializers.SerializerMethodField()

    class Meta:
        model = LigneFacture
        fields = "__all__"

    def get_montant(self, obj):
        return obj.montant()


class FactureSerializer(serializers.ModelSerializer):
    lignes = LigneFactureSerializer(many=True, read_only=True)
    montant_ht = serializers.SerializerMethodField()
    montant_tva = serializers.SerializerMethodField()
    montant_ttc = serializers.SerializerMethodField()

    class Meta:
        model = Facture
        fields = "__all__"

    def get_montant_ht(self, obj):
        return obj.montant_ht()

    def get_montant_tva(self, obj):
        return obj.montant_tva()

    def get_montant_ttc(self, obj):
        return obj.montant_ttc()
