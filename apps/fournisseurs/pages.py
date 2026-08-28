from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from .forms import ClientForm, FournisseurForm
from .models import Client, Fournisseur


class FournisseurListView(ListView):
    model = Fournisseur
    template_name = "fournisseurs/liste.html"
    context_object_name = "fournisseurs"

    def get_queryset(self):
        qs = Fournisseur.objects.all()
        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(nom__icontains=q)
        return qs


class FournisseurCreateView(CreateView):
    model = Fournisseur
    form_class = FournisseurForm
    template_name = "generic_form.html"
    success_url = reverse_lazy("fournisseurs-liste")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Nouveau fournisseur"
        ctx["cancel_url"] = self.success_url
        return ctx

    def form_valid(self, form):
        messages.success(self.request, "Fournisseur ajouté avec succès.")
        return super().form_valid(form)


class FournisseurUpdateView(UpdateView):
    model = Fournisseur
    form_class = FournisseurForm
    template_name = "generic_form.html"
    success_url = reverse_lazy("fournisseurs-liste")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = f"Modifier {self.object.nom}"
        ctx["cancel_url"] = self.success_url
        return ctx


class ClientListView(ListView):
    model = Client
    template_name = "fournisseurs/clients_liste.html"
    context_object_name = "clients"

    def get_queryset(self):
        qs = Client.objects.all()
        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(nom__icontains=q)
        return qs


class ClientCreateView(CreateView):
    model = Client
    form_class = ClientForm
    template_name = "generic_form.html"
    success_url = reverse_lazy("clients-liste")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Nouveau client"
        ctx["cancel_url"] = self.success_url
        return ctx

    def form_valid(self, form):
        messages.success(self.request, "Client ajouté avec succès.")
        return super().form_valid(form)


class ClientUpdateView(UpdateView):
    model = Client
    form_class = ClientForm
    template_name = "generic_form.html"
    success_url = reverse_lazy("clients-liste")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = f"Modifier {self.object.nom}"
        ctx["cancel_url"] = self.success_url
        return ctx
