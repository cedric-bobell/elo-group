from django.db import models
from django.db.models import Sum


class Categorie(models.Model):
    nom = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["nom"]
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"

    def __str__(self):
        return self.nom


class Article(models.Model):
    """Fiche article / matériel (module ①-Matériels)."""

    UNITE_CHOICES = [
        ("unite", "Unité"),
        ("kg", "Kilogramme"),
        ("sac", "Sac"),
        ("m", "Mètre"),
        ("m2", "Mètre carré"),
        ("m3", "Mètre cube"),
        ("l", "Litre"),
        ("tonne", "Tonne"),
        ("lot", "Lot"),
        ("paire", "Paire"),
    ]

    reference = models.CharField(max_length=50, unique=True)
    designation = models.CharField(max_length=255)
    categorie = models.ForeignKey(
        Categorie, on_delete=models.SET_NULL, null=True, blank=True, related_name="articles"
    )
    description = models.TextField(blank=True)
    unite_mesure = models.CharField(max_length=10, choices=UNITE_CHOICES, default="unite")
    photo = models.ImageField(upload_to="articles/%Y/%m/", null=True, blank=True)

    prix_achat = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    prix_vente = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    # Pilotage des stocks (module ④-Niveau de stock)
    seuil_min = models.PositiveIntegerField("Seuil minimum (alerte)", default=0)
    seuil_max = models.PositiveIntegerField("Seuil maximum", default=0)

    fournisseur_principal = models.ForeignKey(
        "fournisseurs.Fournisseur",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="articles_fournis",
    )

    actif = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["designation"]

    def __str__(self):
        return f"{self.reference} - {self.designation}"

    def quantite_totale(self):
        """Quantité en stock, tous dépôts confondus (module ③-Quantité)."""
        total = self.stocks.aggregate(total=Sum("quantite"))["total"]
        return total or 0

    def niveau_global(self):
        qte = self.quantite_totale()
        if qte <= self.seuil_min:
            return "critique"
        if self.seuil_max and qte >= self.seuil_max:
            return "surstock"
        return "normal"
