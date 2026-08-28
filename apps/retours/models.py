from django.db import models
from django.utils import timezone


class Retour(models.Model):
    """Retour client (marchandise renvoyée en stock) ou retour fournisseur (renvoi vers le fournisseur)."""
    TYPE_CHOICES = [
        ("client", "Retour client"),
        ("fournisseur", "Retour fournisseur"),
    ]
    STATUT_CHOICES = [
        ("en_attente", "En attente"),
        ("valide", "Validé"),
        ("refuse", "Refusé"),
    ]

    numero = models.CharField(max_length=50, unique=True)
    type_retour = models.CharField(max_length=15, choices=TYPE_CHOICES)
    article = models.ForeignKey("articles.Article", on_delete=models.PROTECT, related_name="retours")
    depot = models.ForeignKey("stock.Depot", on_delete=models.PROTECT, related_name="retours")
    quantite = models.DecimalField(max_digits=12, decimal_places=2)
    motif = models.CharField(max_length=255)
    chantier = models.ForeignKey(
        "chantiers.Chantier", on_delete=models.SET_NULL, null=True, blank=True, related_name="retours"
    )
    bon_livraison = models.ForeignKey(
        "mouvements.BonLivraison", on_delete=models.SET_NULL, null=True, blank=True, related_name="retours"
    )
    bon_commande = models.ForeignKey(
        "mouvements.BonCommande", on_delete=models.SET_NULL, null=True, blank=True, related_name="retours"
    )
    date_retour = models.DateField(default=timezone.now)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="en_attente")
    traite_par = models.ForeignKey("auth.User", on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ["-date_retour"]

    def __str__(self):
        return f"{self.numero} ({self.get_type_retour_display()})"

    def valider(self, utilisateur=None):
        """Retour client => réintègre le stock. Retour fournisseur => sort le stock."""
        from apps.mouvements.models import MouvementStock

        if self.statut == "valide":
            return
        type_mvt = "entree" if self.type_retour == "client" else "sortie"
        MouvementStock.enregistrer(
            article=self.article, depot=self.depot, type_mouvement=type_mvt,
            quantite=self.quantite, reference_document=self.numero,
            chantier=self.chantier, utilisateur=utilisateur or self.traite_par,
            commentaire=f"Retour {self.get_type_retour_display()} - {self.motif}",
        )
        self.statut = "valide"
        self.save()
