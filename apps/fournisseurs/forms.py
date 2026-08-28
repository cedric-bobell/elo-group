from django import forms
from .models import Fournisseur, Client


class FournisseurForm(forms.ModelForm):
    class Meta:
        model = Fournisseur
        fields = [
            "nom", "contact_nom", "telephone", "email", "adresse", "ville",
            "pays", "delai_livraison_jours", "actif",
        ]


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ["nom", "type_client", "telephone", "email", "adresse", "ville", "actif"]
