from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from .forms import AffectationMaterielForm, ChantierForm
from .models import AffectationMateriel, Chantier


class ChantierListView(ListView):
    model = Chantier
    template_name = "chantiers/liste.html"
    context_object_name = "chantiers"

    def get_queryset(self):
        qs = Chantier.objects.select_related("client", "responsable").all()
        statut = self.request.GET.get("statut")
        if statut:
            qs = qs.filter(statut=statut)
        return qs


class ChantierCreateView(CreateView):
    model = Chantier
    form_class = ChantierForm
    template_name = "generic_form.html"
    success_url = reverse_lazy("chantiers-liste")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Nouveau chantier"
        ctx["cancel_url"] = self.success_url
        return ctx

    def form_valid(self, form):
        messages.success(self.request, "Chantier créé avec succès.")
        return super().form_valid(form)


class ChantierUpdateView(UpdateView):
    model = Chantier
    form_class = ChantierForm
    template_name = "generic_form.html"

    def get_success_url(self):
        return reverse_lazy("chantiers-detail", args=[self.object.pk])

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = f"Modifier {self.object.nom}"
        ctx["cancel_url"] = self.get_success_url()
        return ctx


def chantier_detail(request, pk):
    chantier = get_object_or_404(Chantier.objects.select_related("client", "responsable"), pk=pk)
    affectations = chantier.affectations.select_related("article").all()

    if request.method == "POST":
        form = AffectationMaterielForm(request.POST)
        if form.is_valid():
            affectation = form.save(commit=False)
            affectation.chantier = chantier
            affectation.save()
            messages.success(request, "Matériel affecté au chantier.")
            return redirect("chantiers-detail", pk=chantier.pk)
    else:
        form = AffectationMaterielForm()

    return render(request, "chantiers/detail.html", {
        "chantier": chantier, "affectations": affectations, "form": form,
    })
