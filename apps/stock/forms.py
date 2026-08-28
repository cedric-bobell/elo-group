from django import forms
from .models import Depot


class DepotForm(forms.ModelForm):
    class Meta:
        model = Depot
        fields = ["nom", "adresse", "responsable", "actif"]
