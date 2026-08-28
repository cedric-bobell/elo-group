from django.db import models


class Depot(models.Model):
    """Entrepôt / magasin / dépôt de chantier."""
    nom = models.CharField(max_length=150)
    adresse = models.CharField(max_length=255, blank=True)
    responsable = models.ForeignKey(
        "auth.User", on_delete=models.SET_NULL, null=True, blank=True, related_name="depots_geres"
    )
    actif = models.BooleanField(default=True)

    class Meta:
        ordering = ["nom"]

    def __str__(self):
        return self.nom


class Stock(models.Model):
    """Quantité d'un article dans un dépôt donné (module ③-Quantité)."""
    article = models.ForeignKey(
        "articles.Article", on_delete=models.CASCADE, related_name="stocks"
    )
    depot = models.ForeignKey(Depot, on_delete=models.CASCADE, related_name="stocks")
    quantite = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    date_maj = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("article", "depot")
        ordering = ["article__designation"]

    def __str__(self):
        return f"{self.article} @ {self.depot}: {self.quantite}"

    @property
    def niveau(self):
        """Niveau de stock (module ④) : critique / faible / normal / surstock."""
        seuil_min = self.article.seuil_min
        seuil_max = self.article.seuil_max
        if self.quantite <= seuil_min:
            return "critique"
        if seuil_max and self.quantite >= seuil_max:
            return "surstock"
        if seuil_min and self.quantite <= seuil_min * 1.2:
            return "faible"
        return "normal"
