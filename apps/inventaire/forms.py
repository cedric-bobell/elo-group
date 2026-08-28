from django import forms
from django.forms import modelformset_factory

from apps.stock.models import Depot
from .models import Inventaire, LigneInventaire


class InventaireDepotForm(forms.Form):
    depot = forms.ModelChoiceField(
        queryset=Depot.objects.filter(actif=True), label="Dépôt à inventorier",
    )
    date_inventaire = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date"}), label="Date d'inventaire",
    )


LigneInventaireFormSet = modelformset_factory(
    LigneInventaire, fields=["quantite_physique"], extra=0,
)
