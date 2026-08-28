from django import forms
from .models import Retour


class RetourForm(forms.ModelForm):
    class Meta:
        model = Retour
        fields = [
            "type_retour", "article", "depot", "quantite", "motif",
            "chantier", "bon_livraison", "bon_commande", "date_retour",
        ]
        widgets = {
            "date_retour": forms.DateInput(attrs={"type": "date"}),
            "motif": forms.Textarea(attrs={"rows": 2}),
        }
