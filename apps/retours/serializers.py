from rest_framework import serializers
from .models import Retour


class RetourSerializer(serializers.ModelSerializer):
    class Meta:
        model = Retour
        fields = "__all__"
