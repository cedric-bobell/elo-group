from django.db import models
from django.utils import timezone


class Inventaire(models.Model):
    STATUT_CHOICES = [
        ("en_cours", "En cours"),
        ("termine", "Terminé"),
        ("valide", "Validé"),
    ]

    numero = models.CharField(max_length=50, unique=True)
    depot = models.ForeignKey("stock.Depot", on_delete=models.PROTECT, related_name="inventaires")
    date_inventaire = models.DateField(default=timezone.now)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="en_cours")
    realise_par = models.ForeignKey("auth.User", on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ["-date_inventaire"]

    def __str__(self):
        return self.numero

    def valider(self, utilisateur=None):
        """Ajuste le stock théorique sur la quantité physique constatée, et trace l'écart."""
        from apps.mouvements.models import MouvementStock

        for ligne in self.lignes.all():
            ecart = ligne.quantite_physique - ligne.quantite_theorique
            if ecart == 0:
                continue
            type_mvt = "entree" if ecart > 0 else "sortie"
            MouvementStock.enregistrer(
                article=ligne.article, depot=self.depot, type_mouvement=type_mvt,
                quantite=abs(ecart), reference_document=self.numero,
                utilisateur=utilisateur or self.realise_par,
                commentaire=f"Ajustement inventaire {self.numero}",
            )
        self.statut = "valide"
        self.save()


class LigneInventaire(models.Model):
    inventaire = models.ForeignKey(Inventaire, on_delete=models.CASCADE, related_name="lignes")
    article = models.ForeignKey("articles.Article", on_delete=models.PROTECT)
    quantite_theorique = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    quantite_physique = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.article}: théo={self.quantite_theorique} phys={self.quantite_physique}"

    @property
    def ecart(self):
        return self.quantite_physique - self.quantite_theorique
