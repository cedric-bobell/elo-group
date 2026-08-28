from django.db import models
from django.utils import timezone
from decimal import Decimal


class Facture(models.Model):
    STATUT_CHOICES = [
        ("brouillon", "Brouillon"),
        ("envoyee", "Envoyée"),
        ("payee", "Payée"),
        ("en_retard", "En retard"),
        ("annulee", "Annulée"),
    ]

    numero = models.CharField(max_length=50, unique=True)
    client = models.ForeignKey("fournisseurs.Client", on_delete=models.PROTECT, related_name="factures")
    chantier = models.ForeignKey(
        "chantiers.Chantier", on_delete=models.SET_NULL, null=True, blank=True, related_name="factures"
    )
    bon_livraison = models.ForeignKey(
        "mouvements.BonLivraison", on_delete=models.SET_NULL, null=True, blank=True, related_name="factures"
    )
    date_facture = models.DateField(default=timezone.now)
    date_echeance = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="brouillon")
    taux_tva = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("18.00"))

    class Meta:
        ordering = ["-date_facture"]

    def __str__(self):
        return self.numero

    def montant_ht(self):
        return sum((l.quantite * l.prix_unitaire for l in self.lignes.all()), Decimal("0"))

    def montant_tva(self):
        return self.montant_ht() * self.taux_tva / Decimal("100")

    def montant_ttc(self):
        return self.montant_ht() + self.montant_tva()


class LigneFacture(models.Model):
    facture = models.ForeignKey(Facture, on_delete=models.CASCADE, related_name="lignes")
    article = models.ForeignKey("articles.Article", on_delete=models.PROTECT)
    quantite = models.DecimalField(max_digits=12, decimal_places=2)
    prix_unitaire = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.article} x{self.quantite}"

    def montant(self):
        return self.quantite * self.prix_unitaire
