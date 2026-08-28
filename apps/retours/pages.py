from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.generic import ListView

from apps.core.utils import generer_numero

from .forms import RetourForm
from .models import Retour


class RetourListView(ListView):
    model = Retour
    template_name = "retours/liste.html"
    context_object_name = "retours"

    def get_queryset(self):
        qs = Retour.objects.select_related("article", "depot", "chantier").all()
        statut = self.request.GET.get("statut")
        if statut:
            qs = qs.filter(statut=statut)
        return qs


@login_required
def retour_creer(request):
    if request.method == "POST":
        form = RetourForm(request.POST)
        if form.is_valid():
            retour = form.save(commit=False)
            retour.numero = generer_numero("RET", Retour)
            retour.traite_par = request.user
            retour.save()
            messages.success(request, f"Retour {retour.numero} enregistré. Validez-le pour l'appliquer au stock.")
            return redirect("retours-detail", pk=retour.pk)
    else:
        form = RetourForm()

    return render(request, "generic_form.html", {
        "form": form, "page_title": "Nouveau retour", "cancel_url": reverse("retours-liste"),
    })


def retour_detail(request, pk):
    retour = get_object_or_404(Retour.objects.select_related("article", "depot", "chantier"), pk=pk)
    if request.method == "POST" and "valider" in request.POST and retour.statut != "valide":
        retour.valider(utilisateur=request.user)
        messages.success(request, f"Retour {retour.numero} validé : le stock a été mis à jour.")
        return redirect("retours-detail", pk=retour.pk)
    if request.method == "POST" and "refuser" in request.POST and retour.statut == "en_attente":
        retour.statut = "refuse"
        retour.save()
        messages.info(request, f"Retour {retour.numero} refusé.")
        return redirect("retours-detail", pk=retour.pk)
    return render(request, "retours/detail.html", {"retour": retour})
