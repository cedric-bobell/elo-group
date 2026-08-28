from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.generic import ListView

from apps.core.utils import generer_numero
from apps.stock.models import Stock

from .forms import InventaireDepotForm, LigneInventaireFormSet
from .models import Inventaire, LigneInventaire


class InventaireListView(ListView):
    model = Inventaire
    template_name = "inventaire/liste.html"
    context_object_name = "inventaires"

    def get_queryset(self):
        return Inventaire.objects.select_related("depot").all()


@login_required
def inventaire_creer(request):
    """Démarre un nouvel inventaire : reprend le stock théorique actuel du dépôt choisi."""
    if request.method == "POST":
        form = InventaireDepotForm(request.POST)
        if form.is_valid():
            depot = form.cleaned_data["depot"]
            inventaire = Inventaire.objects.create(
                numero=generer_numero("INV", Inventaire),
                depot=depot,
                date_inventaire=form.cleaned_data["date_inventaire"],
                realise_par=request.user,
            )
            stocks = Stock.objects.filter(depot=depot).select_related("article")
            for s in stocks:
                LigneInventaire.objects.create(
                    inventaire=inventaire, article=s.article,
                    quantite_theorique=s.quantite, quantite_physique=s.quantite,
                )
            if not stocks.exists():
                messages.info(request, "Ce dépôt ne contient encore aucun article en stock.")
            messages.success(request, f"Inventaire {inventaire.numero} démarré avec {stocks.count()} article(s).")
            return redirect("inventaire_detail", pk=inventaire.pk)
    else:
        form = InventaireDepotForm(initial={"date_inventaire": timezone.now().date()})

    return render(request, "inventaire/creer.html", {"form": form})


@login_required
def inventaire_detail(request, pk):
    inventaire = get_object_or_404(Inventaire.objects.select_related("depot"), pk=pk)
    qs = LigneInventaire.objects.filter(inventaire=inventaire).select_related("article")

    if request.method == "POST" and "valider" in request.POST and inventaire.statut != "valide":
        inventaire.valider(utilisateur=request.user)
        return redirect("inventaire_detail", pk=inventaire.pk)

    if request.method == "POST" and "enregistrer" in request.POST and inventaire.statut != "valide":
        formset = LigneInventaireFormSet(request.POST, queryset=qs)
        if formset.is_valid():
            formset.save()
            inventaire.statut = "termine"
            inventaire.save()
            messages.success(request, "Quantités physiques enregistrées.")
            return redirect("inventaire-detail", pk=inventaire.pk)
    else:
        formset = LigneInventaireFormSet(queryset=qs)

    return render(request, "inventaire/inventaire_detail.html", {
        "inventaire": inventaire, "formset": formset,
    })


@login_required
def inventaire_valide(request, pk):
    inventaire = get_object_or_404(
        Inventaire.objects.select_related("depot", "realise_par").prefetch_related("lignes__article"),
        pk=pk,
    )
    return render(request, "inventaire/inventaire_detail.html", {
        "inventaire": inventaire,
        "lignes": inventaire.lignes.all(),
    })


inventaire_validation = inventaire_valide
