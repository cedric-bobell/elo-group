from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import ListView

from apps.core.utils import generer_numero

from .forms import (
    BonCommandeForm, LigneBonCommandeFormSet,
    BonReceptionForm, LigneBonReceptionFormSet,
    BonLivraisonForm, LigneBonLivraisonFormSet,
)
from .models import BonCommande, BonReception, BonLivraison, MouvementStock


# ---------------------------------------------------------------- Achats (BonCommande)

class BonCommandeListView(ListView):
    model = BonCommande
    template_name = "mouvements/commandes_liste.html"
    context_object_name = "commandes"

    def get_queryset(self):
        qs = BonCommande.objects.select_related("fournisseur", "chantier").all()
        statut = self.request.GET.get("statut")
        if statut:
            qs = qs.filter(statut=statut)
        return qs


@login_required
def bon_commande_creer(request):
    if request.method == "POST":
        form = BonCommandeForm(request.POST)
        formset = LigneBonCommandeFormSet(request.POST, instance=BonCommande())
        if form.is_valid() and formset.is_valid():
            commande = form.save(commit=False)
            commande.numero = generer_numero("BC", BonCommande)
            commande.cree_par = request.user
            commande.save()
            formset.instance = commande
            formset.save()
            messages.success(request, f"Bon de commande {commande.numero} créé avec succès.")
            return redirect("commandes-detail", pk=commande.pk)
    else:
        form = BonCommandeForm()
        formset = LigneBonCommandeFormSet(instance=BonCommande())

    return render(request, "mouvements/commande_form.html", {
        "form": form, "formset": formset, "page_title": "Nouveau bon de commande",
    })


def bon_commande_detail(request, pk):
    commande = get_object_or_404(BonCommande.objects.select_related("fournisseur", "chantier"), pk=pk)
    if request.method == "POST" and "changer_statut" in request.POST:
        nouveau = request.POST.get("changer_statut")
        if nouveau in dict(BonCommande.STATUT_CHOICES):
            commande.statut = nouveau
            commande.save()
            messages.success(request, f"Statut mis à jour : {commande.get_statut_display()}.")
        return redirect("commandes-detail", pk=commande.pk)
    return render(request, "mouvements/commande_detail.html", {"commande": commande})


# ---------------------------------------------------------------- Réceptions (entrées de stock)

class BonReceptionListView(ListView):
    model = BonReception
    template_name = "mouvements/receptions_liste.html"
    context_object_name = "receptions"

    def get_queryset(self):
        return BonReception.objects.select_related("fournisseur", "depot", "bon_commande").all()


@login_required
def bon_reception_creer(request):
    if request.method == "POST":
        form = BonReceptionForm(request.POST)
        formset = LigneBonReceptionFormSet(request.POST, instance=BonReception())
        if form.is_valid() and formset.is_valid():
            reception = form.save(commit=False)
            reception.numero = generer_numero("BR", BonReception)
            reception.recu_par = request.user
            reception.save()
            formset.instance = reception
            formset.save()
            messages.success(request, f"Bon de réception {reception.numero} créé. Validez-le pour mettre à jour le stock.")
            return redirect("receptions-detail", pk=reception.pk)
    else:
        form = BonReceptionForm()
        formset = LigneBonReceptionFormSet(instance=BonReception())

    return render(request, "mouvements/reception_form.html", {
        "form": form, "formset": formset, "page_title": "Nouveau bon de réception",
    })


def bon_reception_detail(request, pk):
    reception = get_object_or_404(
        BonReception.objects.select_related("fournisseur", "depot", "bon_commande"), pk=pk
    )
    if request.method == "POST" and "valider" in request.POST:
        reception.valider(utilisateur=request.user)
        messages.success(request, f"Réception {reception.numero} validée : le stock a été mis à jour.")
        return redirect("receptions-detail", pk=reception.pk)
    return render(request, "mouvements/reception_detail.html", {"reception": reception})


# ---------------------------------------------------------------- Livraisons (sorties de stock)

class BonLivraisonListView(ListView):
    model = BonLivraison
    template_name = "mouvements/livraisons_liste.html"
    context_object_name = "livraisons"

    def get_queryset(self):
        return BonLivraison.objects.select_related("client", "chantier", "depot").all()


@login_required
def bon_livraison_creer(request):
    if request.method == "POST":
        form = BonLivraisonForm(request.POST)
        formset = LigneBonLivraisonFormSet(request.POST, instance=BonLivraison())
        if form.is_valid() and formset.is_valid():
            livraison = form.save(commit=False)
            livraison.numero = generer_numero("BL", BonLivraison)
            livraison.livre_par = request.user
            livraison.save()
            formset.instance = livraison
            formset.save()
            messages.success(request, f"Bon de livraison {livraison.numero} créé. Validez-le pour sortir le stock.")
            return redirect("livraisons-detail", pk=livraison.pk)
    else:
        form = BonLivraisonForm()
        formset = LigneBonLivraisonFormSet(instance=BonLivraison())

    return render(request, "mouvements/livraison_form.html", {
        "form": form, "formset": formset, "page_title": "Nouveau bon de livraison",
    })


def bon_livraison_detail(request, pk):
    livraison = get_object_or_404(
        BonLivraison.objects.select_related("client", "chantier", "depot"), pk=pk
    )
    if request.method == "POST" and "valider" in request.POST:
        livraison.valider(utilisateur=request.user)
        messages.success(request, f"Livraison {livraison.numero} validée : le stock a été mis à jour.")
        return redirect("livraisons-detail", pk=livraison.pk)
    return render(request, "mouvements/livraison_detail.html", {"livraison": livraison})


# ---------------------------------------------------------------- Traçabilité

class MouvementStockListView(ListView):
    model = MouvementStock
    template_name = "mouvements/tracabilite_liste.html"
    context_object_name = "mouvements"
    paginate_by = 40

    def get_queryset(self):
        qs = MouvementStock.objects.select_related("article", "depot", "chantier", "utilisateur").all()
        type_mvt = self.request.GET.get("type")
        q = self.request.GET.get("q")
        if type_mvt:
            qs = qs.filter(type_mouvement=type_mvt)
        if q:
            qs = qs.filter(article__designation__icontains=q)
        return qs
