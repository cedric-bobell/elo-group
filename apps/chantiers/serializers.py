from rest_framework import serializers
from .models import Chantier, AffectationMateriel


class AffectationMaterielSerializer(serializers.ModelSerializer):
    class Meta:
        model = AffectationMateriel
        fields = "__all__"


class ChantierSerializer(serializers.ModelSerializer):
    affectations = AffectationMaterielSerializer(many=True, read_only=True)

    class Meta:
        model = Chantier
        fields = "__all__"
