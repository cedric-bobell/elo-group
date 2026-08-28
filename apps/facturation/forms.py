from django import forms
from django.forms import inlineformset_factory

from .models import Facture, LigneFacture


class FactureForm(forms.ModelForm):
    class Meta:
        model = Facture
        fields = ["client", "chantier", "bon_livraison", "date_facture", "date_echeance", "taux_tva"]
        widgets = {
            "date_facture": forms.DateInput(attrs={"type": "date"}),
            "date_echeance": forms.DateInput(attrs={"type": "date"}),
        }


LigneFactureFormSet = inlineformset_factory(
    Facture, LigneFacture,
    fields=["article", "quantite", "prix_unitaire"],
    extra=3, can_delete=True,
)
