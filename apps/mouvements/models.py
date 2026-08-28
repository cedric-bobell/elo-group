from django.db import models
from django.db import transaction
from django.utils import timezone


class MouvementStock(models.Model):
    """Traçabilité : chaque entrée/sortie de stock laisse une trace horodatée."""
    TYPE_CHOICES = [
        ("entree", "Entrée"),
        ("sortie", "Sortie"),
    ]

    article = models.ForeignKey("articles.Article", on_delete=models.PROTECT, related_name="mouvements")
    depot = models.ForeignKey("stock.Depot", on_delete=models.PROTECT, related_name="mouvements")
    type_mouvement = models.CharField(max_length=10, choices=TYPE_CHOICES)
    quantite = models.DecimalField(max_digits=12, decimal_places=2)
    quantite_avant = models.DecimalField(max_digits=12, decimal_places=2)
    quantite_apres = models.DecimalField(max_digits=12, decimal_places=2)
    reference_document = models.CharField(max_length=100, blank=True)
    chantier = models.ForeignKey(
        "chantiers.Chantier", on_delete=models.SET_NULL, null=True, blank=True, related_name="mouvements"
    )
    utilisateur = models.ForeignKey("auth.User", on_delete=models.SET_NULL, null=True, blank=True)
    date_mouvement = models.DateTimeField(auto_now_add=True)
    commentaire = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ["-date_mouvement"]

    def __str__(self):
        return f"{self.type_mouvement} {self.quantite} {self.article} ({self.reference_document})"

    @staticmethod
    def enregistrer(article, depot, type_mouvement, quantite, reference_document="",
                     chantier=None, utilisateur=None, commentaire=""):
        """Crée le mouvement ET met à jour la table Stock, de façon atomique."""
        from apps.stock.models import Stock

        with transaction.atomic():
            stock, _ = Stock.objects.select_for_update().get_or_create(
                article=article, depot=depot, defaults={"quantite": 0}
            )
            quantite_avant = stock.quantite
            if type_mouvement == "entree":
                stock.quantite = quantite_avant + quantite
            else:
                stock.quantite = quantite_avant - quantite
            stock.save()

            return MouvementStock.objects.create(
                article=article, depot=depot, type_mouvement=type_mouvement,
                quantite=quantite, quantite_avant=quantite_avant, quantite_apres=stock.quantite,
                reference_document=reference_document, chantier=chantier,
                utilisateur=utilisateur, commentaire=commentaire,
            )


class BonCommande(models.Model):
    """Bon de commande envoyé à un fournisseur."""
    STATUT_CHOICES = [
        ("brouillon", "Brouillon"),
        ("envoye", "Envoyé"),
        ("confirme", "Confirmé"),
        ("recu", "Reçu"),
        ("annule", "Annulé"),
    ]

    numero = models.CharField(max_length=50, unique=True)
    fournisseur = models.ForeignKey("fournisseurs.Fournisseur", on_delete=models.PROTECT, related_name="commandes")
    chantier = models.ForeignKey(
        "chantiers.Chantier", on_delete=models.SET_NULL, null=True, blank=True, related_name="commandes"
    )
    date_commande = models.DateField(default=timezone.now)
    date_livraison_prevue = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="brouillon")
    cree_par = models.ForeignKey("auth.User", on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ["-date_commande"]

    def __str__(self):
        return self.numero

    def total_ht(self):
        return sum((l.quantite * l.prix_unitaire for l in self.lignes.all()), 0)


class LigneBonCommande(models.Model):
    bon_commande = models.ForeignKey(BonCommande, on_delete=models.CASCADE, related_name="lignes")
    article = models.ForeignKey("articles.Article", on_delete=models.PROTECT)
    quantite = models.DecimalField(max_digits=12, decimal_places=2)
    prix_unitaire = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.article} x{self.quantite}"


class BonReception(models.Model):
    """Réception physique de marchandise (génère une entrée de stock)."""
    STATUT_CHOICES = [
        ("en_attente", "En attente"),
        ("validee", "Validée"),
        ("litige", "Litige"),
    ]

    numero = models.CharField(max_length=50, unique=True)
    bon_commande = models.ForeignKey(
        BonCommande, on_delete=models.SET_NULL, null=True, blank=True, related_name="receptions"
    )
    fournisseur = models.ForeignKey("fournisseurs.Fournisseur", on_delete=models.PROTECT)
    depot = models.ForeignKey("stock.Depot", on_delete=models.PROTECT, related_name="receptions")
    date_reception = models.DateField(default=timezone.now)
    recu_par = models.ForeignKey("auth.User", on_delete=models.SET_NULL, null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="en_attente")

    class Meta:
        ordering = ["-date_reception"]

    def __str__(self):
        return self.numero

    def valider(self, utilisateur=None):
        """Valide la réception : crée les mouvements d'entrée et met à jour le stock."""
        if self.statut == "validee":
            return
        for ligne in self.lignes.all():
            MouvementStock.enregistrer(
                article=ligne.article, depot=self.depot, type_mouvement="entree",
                quantite=ligne.quantite_recue, reference_document=self.numero,
                utilisateur=utilisateur or self.recu_par,
                commentaire=f"Réception {self.numero}",
            )
        self.statut = "validee"
        self.save()


class LigneBonReception(models.Model):
    bon_reception = models.ForeignKey(BonReception, on_delete=models.CASCADE, related_name="lignes")
    article = models.ForeignKey("articles.Article", on_delete=models.PROTECT)
    quantite_commandee = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    quantite_recue = models.DecimalField(max_digits=12, decimal_places=2)
    conforme = models.BooleanField(default=True)
    observation = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.article} : {self.quantite_recue} reçu(s)"


class BonLivraison(models.Model):
    """Sortie de stock vers un client ou un chantier."""
    STATUT_CHOICES = [
        ("en_attente", "En attente"),
        ("livree", "Livrée"),
        ("annulee", "Annulée"),
    ]

    numero = models.CharField(max_length=50, unique=True)
    client = models.ForeignKey(
        "fournisseurs.Client", on_delete=models.SET_NULL, null=True, blank=True, related_name="livraisons"
    )
    chantier = models.ForeignKey(
        "chantiers.Chantier", on_delete=models.SET_NULL, null=True, blank=True, related_name="livraisons"
    )
    depot = models.ForeignKey("stock.Depot", on_delete=models.PROTECT, related_name="livraisons")
    date_livraison = models.DateField(default=timezone.now)
    livre_par = models.ForeignKey("auth.User", on_delete=models.SET_NULL, null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="en_attente")

    class Meta:
        ordering = ["-date_livraison"]

    def __str__(self):
        return self.numero

    def valider(self, utilisateur=None):
        """Valide la livraison : crée les mouvements de sortie et met à jour le stock."""
        if self.statut == "livree":
            return
        for ligne in self.lignes.all():
            MouvementStock.enregistrer(
                article=ligne.article, depot=self.depot, type_mouvement="sortie",
                quantite=ligne.quantite, reference_document=self.numero,
                chantier=self.chantier, utilisateur=utilisateur or self.livre_par,
                commentaire=f"Livraison {self.numero}",
            )
        self.statut = "livree"
        self.save()


class LigneBonLivraison(models.Model):
    bon_livraison = models.ForeignKey(BonLivraison, on_delete=models.CASCADE, related_name="lignes")
    article = models.ForeignKey("articles.Article", on_delete=models.PROTECT)
    quantite = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.article} x{self.quantite}"
