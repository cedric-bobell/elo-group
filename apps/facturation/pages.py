import io

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.views.generic import ListView

from apps.core.utils import generer_numero

from .forms import FactureForm, LigneFactureFormSet
from .models import Facture


class FactureListView(ListView):
    model = Facture
    template_name = "facturation/liste.html"
    context_object_name = "factures"

    def get_queryset(self):
        qs = Facture.objects.select_related("client", "chantier").all()
        statut = self.request.GET.get("statut")
        if statut:
            qs = qs.filter(statut=statut)
        return qs


@login_required
def facture_creer(request):
    if request.method == "POST":
        form = FactureForm(request.POST)
        formset = LigneFactureFormSet(request.POST, instance=Facture())
        if form.is_valid() and formset.is_valid():
            facture = form.save(commit=False)
            facture.numero = generer_numero("FAC", Facture)
            facture.save()
            formset.instance = facture
            formset.save()
            messages.success(request, f"Facture {facture.numero} créée avec succès.")
            return redirect("facturation-detail", pk=facture.pk)
    else:
        form = FactureForm()
        formset = LigneFactureFormSet(instance=Facture())

    return render(request, "facturation/facture_form.html", {
        "form": form, "formset": formset, "page_title": "Nouvelle facture",
    })


def facture_detail(request, pk):
    facture = get_object_or_404(Facture.objects.select_related("client", "chantier"), pk=pk)
    if request.method == "POST" and "changer_statut" in request.POST:
        nouveau = request.POST.get("changer_statut")
        if nouveau in dict(Facture.STATUT_CHOICES):
            facture.statut = nouveau
            facture.save()
            messages.success(request, f"Statut mis à jour : {facture.get_statut_display()}.")
        return redirect("facturation-detail", pk=facture.pk)
    return render(request, "facturation/facture_detail.html", {"facture": facture})


def facture_pdf(request, pk):
    """Génère la facture au format PDF (module facturation en PDF demandé)."""
    facture = get_object_or_404(Facture.objects.select_related("client", "chantier"), pk=pk)
    html = render_to_string("facturation/facture_pdf.html", {"facture": facture})

    try:
        from xhtml2pdf import pisa
    except ImportError:
        return HttpResponse(
            "Le module 'xhtml2pdf' n'est pas installé. Lancez : pip install xhtml2pdf",
            status=500,
        )

    buffer = io.BytesIO()
    pisa.CreatePDF(src=html, dest=buffer)
    buffer.seek(0)
    response = HttpResponse(buffer, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{facture.numero}.pdf"'
    return response
