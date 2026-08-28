from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .forms import DepotForm
from .models import Depot, Stock


class DepotListView(ListView):
    model = Depot
    template_name = "stock/depots_liste.html"
    context_object_name = "depots"


class DepotCreateView(CreateView):
    model = Depot
    form_class = DepotForm
    template_name = "generic_form.html"
    success_url = reverse_lazy("depots-liste")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Nouveau dépôt"
        ctx["cancel_url"] = self.success_url
        return ctx

    def form_valid(self, form):
        messages.success(self.request, "Dépôt créé avec succès.")
        return super().form_valid(form)


class StockListView(ListView):
    """Pilotage des stocks : quantité + niveau par article et par dépôt (modules ③ et ④)."""
    model = Stock
    template_name = "stock/stock_liste.html"
    context_object_name = "stocks"
    paginate_by = 40

    def get_queryset(self):
        qs = Stock.objects.select_related("article", "depot").all()
        depot_id = self.request.GET.get("depot")
        niveau = self.request.GET.get("niveau")
        q = self.request.GET.get("q")
        if depot_id:
            qs = qs.filter(depot_id=depot_id)
        if q:
            qs = qs.filter(article__designation__icontains=q)
        if niveau:
            qs = [s for s in qs if s.niveau == niveau]
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["depots"] = Depot.objects.filter(actif=True)
        ctx["depot_id"] = self.request.GET.get("depot", "")
        ctx["niveau"] = self.request.GET.get("niveau", "")
        ctx["q"] = self.request.GET.get("q", "")
        return ctx
