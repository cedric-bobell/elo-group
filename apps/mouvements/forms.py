from django import forms
from django.forms import inlineformset_factory

from .models import (
    BonCommande, LigneBonCommande,
    BonReception, LigneBonReception,
    BonLivraison, LigneBonLivraison,
)


class BonCommandeForm(forms.ModelForm):
    class Meta:
        model = BonCommande
        fields = ["fournisseur", "chantier", "date_commande", "date_livraison_prevue"]
        widgets = {
            "date_commande": forms.DateInput(attrs={"type": "date"}),
            "date_livraison_prevue": forms.DateInput(attrs={"type": "date"}),
        }


LigneBonCommandeFormSet = inlineformset_factory(
    BonCommande, LigneBonCommande,
    fields=["article", "quantite", "prix_unitaire"],
    extra=3, can_delete=True,
)


class BonReceptionForm(forms.ModelForm):
    class Meta:
        model = BonReception
        fields = ["bon_commande", "fournisseur", "depot", "date_reception"]
        widgets = {
            "date_reception": forms.DateInput(attrs={"type": "date"}),
        }


LigneBonReceptionFormSet = inlineformset_factory(
    BonReception, LigneBonReception,
    fields=["article", "quantite_commandee", "quantite_recue", "conforme", "observation"],
    extra=3, can_delete=True,
)


class BonLivraisonForm(forms.ModelForm):
    class Meta:
        model = BonLivraison
        fields = ["client", "chantier", "depot", "date_livraison"]
        widgets = {
            "date_livraison": forms.DateInput(attrs={"type": "date"}),
        }


LigneBonLivraisonFormSet = inlineformset_factory(
    BonLivraison, LigneBonLivraison,
    fields=["article", "quantite"],
    extra=3, can_delete=True,
)
