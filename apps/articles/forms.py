from django import forms
from django.core.validators import MinValueValidator

from apps.stock.models import Depot

from .models import Article, Categorie


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = [
            "reference", "designation", "categorie", "description", "unite_mesure",
            "photo", "prix_achat", "prix_vente", "seuil_min", "seuil_max",
            "fournisseur_principal", "actif",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }


class CategorieForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ["nom", "description"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }


class StockInitialForm(forms.Form):
    depot = forms.ModelChoiceField(
        queryset=Depot.objects.filter(actif=True),
        empty_label="Sélectionner un dépôt",
        label="Dépôt",
    )
    quantite = forms.DecimalField(
        label="Quantité",
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
    )
    commentaire = forms.CharField(
        label="Commentaire",
        required=False,
        max_length=255,
        widget=forms.TextInput(attrs={"placeholder": "Commentaire facultatif"}),
    )
