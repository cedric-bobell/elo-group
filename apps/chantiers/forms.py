from django import forms
from .models import Chantier, AffectationMateriel


class ChantierForm(forms.ModelForm):
    class Meta:
        model = Chantier
        fields = [
            "code", "nom", "client", "adresse", "responsable",
            "date_debut", "date_fin_prevue", "date_fin_reelle",
            "statut", "budget", "description",
        ]
        widgets = {
            "date_debut": forms.DateInput(attrs={"type": "date"}),
            "date_fin_prevue": forms.DateInput(attrs={"type": "date"}),
            "date_fin_reelle": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 3}),
        }


class AffectationMaterielForm(forms.ModelForm):
    class Meta:
        model = AffectationMateriel
        fields = ["article", "quantite", "date_retour_prevue", "statut"]
        widgets = {
            "date_retour_prevue": forms.DateInput(attrs={"type": "date"}),
        }
