from django.db import models


class Chantier(models.Model):
    """Suivi des travaux : un chantier consomme du matériel depuis le stock."""
    STATUT_CHOICES = [
        ("en_attente", "En attente"),
        ("en_cours", "En cours"),
        ("suspendu", "Suspendu"),
        ("termine", "Terminé"),
    ]

    code = models.CharField(max_length=30, unique=True)
    nom = models.CharField(max_length=200)
    client = models.ForeignKey(
        "fournisseurs.Client", on_delete=models.SET_NULL, null=True, blank=True, related_name="chantiers"
    )
    adresse = models.CharField(max_length=255, blank=True)
    responsable = models.ForeignKey(
        "auth.User", on_delete=models.SET_NULL, null=True, blank=True, related_name="chantiers_geres"
    )
    date_debut = models.DateField(null=True, blank=True)
    date_fin_prevue = models.DateField(null=True, blank=True)
    date_fin_reelle = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="en_attente")
    budget = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["-date_debut"]

    def __str__(self):
        return f"{self.code} - {self.nom}"


class AffectationMateriel(models.Model):
    """Matériel affecté / sorti pour un chantier donné."""
    STATUT_CHOICES = [
        ("affecte", "Affecté"),
        ("retourne", "Retourné"),
        ("perdu", "Perdu / cassé"),
    ]

    chantier = models.ForeignKey(Chantier, on_delete=models.CASCADE, related_name="affectations")
    article = models.ForeignKey("articles.Article", on_delete=models.PROTECT, related_name="affectations")
    quantite = models.DecimalField(max_digits=12, decimal_places=2)
    date_affectation = models.DateField(auto_now_add=True)
    date_retour_prevue = models.DateField(null=True, blank=True)
    date_retour_reelle = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="affecte")

    class Meta:
        ordering = ["-date_affectation"]

    def __str__(self):
        return f"{self.article} x{self.quantite} -> {self.chantier}"
