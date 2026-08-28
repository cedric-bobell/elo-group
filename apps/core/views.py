from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import redirect, render

from apps.stock.models import Stock
from apps.articles.models import Article
from apps.chantiers.models import Chantier
from apps.mouvements.models import MouvementStock, BonCommande
from apps.fournisseurs.models import Fournisseur, Client
from apps.facturation.models import Facture
from apps.retours.models import Retour
from apps.inventaire.models import Inventaire


def accueil(request):
    """Page racine : renvoie vers le tableau de bord si connecté, sinon vers la connexion."""
    if request.user.is_authenticated:
        return redirect("dashboard")
    return redirect("connexion")


@login_required
def recherche_globale(request):
    """Recherche transversale : articles, fournisseurs, clients (barre de recherche du topbar)."""
    q = request.GET.get("q", "").strip()
    articles = fournisseurs = clients = []
    if q:
        articles = Article.objects.filter(designation__icontains=q) | Article.objects.filter(reference__icontains=q)
        articles = articles.distinct()[:20]
        fournisseurs = Fournisseur.objects.filter(nom__icontains=q)[:20]
        clients = Client.objects.filter(nom__icontains=q)[:20]

    return render(request, "recherche_resultats.html", {
        "q": q, "articles": articles, "fournisseurs": fournisseurs, "clients": clients,
    })


@login_required
def dashboard(request):
    """Vue d'ensemble : pilotage des stocks + activité de tous les modules métier."""
    stocks = Stock.objects.select_related("article", "depot").all()
    alertes = [s for s in stocks if s.niveau in ("critique", "faible")]
    nb_stocks_normaux = len([s for s in stocks if s.niveau == "normal"])
    nb_stocks_surstock = len([s for s in stocks if s.niveau == "surstock"])
    nb_total_stocks = stocks.count()
    quantite_totale = stocks.aggregate(total=Sum("quantite"))["total"] or 0

    # Répartition en degrés pour le donut CSS (conic-gradient), sur 360°
    if nb_total_stocks:
        deg_alertes = round(len(alertes) / nb_total_stocks * 360)
        deg_normal = round(nb_stocks_normaux / nb_total_stocks * 360)
    else:
        deg_alertes = 0
        deg_normal = 0

    commandes_en_cours = BonCommande.objects.exclude(statut__in=("recu", "annule"))
    montant_commandes_en_cours = sum((c.total_ht() for c in commandes_en_cours), 0)

    factures = Facture.objects.all()
    factures_impayees = factures.filter(statut__in=("envoyee", "en_retard"))
    montant_factures_impayees = sum((f.montant_ttc() for f in factures_impayees), 0)

    context = {
        # KPIs principaux
        "nb_articles": Article.objects.filter(actif=True).count(),
        "quantite_totale": quantite_totale,
        "nb_alertes": len(alertes),
        "nb_chantiers_actifs": Chantier.objects.filter(statut="en_cours").count(),

        # Pilotage des stocks
        "alertes": alertes[:8],
        "nb_stocks_normaux": nb_stocks_normaux,
        "nb_stocks_surstock": nb_stocks_surstock,
        "deg_alertes": deg_alertes,
        "deg_normal": deg_normal,

        # Achats / fournisseurs
        "nb_commandes_en_cours": commandes_en_cours.count(),
        "montant_commandes_en_cours": montant_commandes_en_cours,
        "nb_fournisseurs": Fournisseur.objects.filter(actif=True).count(),
        "nb_clients": Client.objects.filter(actif=True).count(),
        "dernieres_commandes": commandes_en_cours.select_related("fournisseur")[:5],

        # Facturation
        "nb_factures_impayees": factures_impayees.count(),
        "montant_factures_impayees": montant_factures_impayees,
        "nb_factures_payees": factures.filter(statut="payee").count(),

        # Retours & inventaire
        "nb_retours_en_attente": Retour.objects.filter(statut="en_attente").count(),
        "nb_inventaires_en_cours": Inventaire.objects.filter(statut="en_cours").count(),

        # Traçabilité
        "derniers_mouvements": MouvementStock.objects.select_related(
            "article", "depot"
        ).order_by("-date_mouvement")[:8],
    }
    return render(request, "dashboard.html", context)