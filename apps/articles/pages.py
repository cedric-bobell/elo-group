from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import ProtectedError
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from apps.mouvements.models import MouvementStock

from .forms import ArticleForm, CategorieForm, StockInitialForm
from .models import Article, Categorie


class ArticleListView(ListView):
    model = Article
    template_name = "articles/list.html"
    context_object_name = "articles"
    paginate_by = 25

    def get_queryset(self):
        qs = Article.objects.select_related("categorie", "fournisseur_principal").all()
        q = self.request.GET.get("q")
        categorie = self.request.GET.get("categorie")
        if q:
            qs = qs.filter(designation__icontains=q) | qs.filter(reference__icontains=q)
        if categorie:
            qs = qs.filter(categorie_id=categorie)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["categories"] = Categorie.objects.all()
        ctx["q"] = self.request.GET.get("q", "")
        ctx["categorie_id"] = self.request.GET.get("categorie", "")
        return ctx


class ArticleDetailView(DetailView):
    model = Article
    template_name = "articles/detail.html"
    context_object_name = "article"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["stocks"] = self.object.stocks.select_related("depot").all()
        return ctx


@login_required
def article_stock_initial(request, article_id):
    article = get_object_or_404(Article, pk=article_id)
    form = StockInitialForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        commentaire = form.cleaned_data["commentaire"].strip()
        MouvementStock.enregistrer(
            article=article,
            depot=form.cleaned_data["depot"],
            type_mouvement="entree",
            quantite=form.cleaned_data["quantite"],
            reference_document="Stock initial",
            utilisateur=request.user,
            commentaire=f"Stock initial{': ' + commentaire if commentaire else ''}",
        )
        messages.success(request, f"Stock initial déclaré pour « {article.designation} ».")
        return redirect("articles-detail", pk=article.pk)

    return render(
        request,
        "articles/stock_initial.html",
        {"article": article, "form": form},
    )


@login_required
def categorie_creer_ajax(request):
    """Création rapide d'une catégorie depuis le formulaire article, sans changer de page."""
    if request.method != "POST":
        return JsonResponse({"error": "Méthode non autorisée."}, status=405)

    nom = request.POST.get("nom", "").strip()
    if not nom:
        return JsonResponse({"error": "Le nom de la catégorie est obligatoire."}, status=400)

    if Categorie.objects.filter(nom__iexact=nom).exists():
        return JsonResponse({"error": f"La catégorie « {nom} » existe déjà."}, status=400)

    categorie = Categorie.objects.create(nom=nom)
    return JsonResponse({"id": categorie.id, "nom": categorie.nom})


class ArticleCreateView(CreateView):
    model = Article
    form_class = ArticleForm
    template_name = "articles/form.html"
    success_url = reverse_lazy("articles-liste")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Nouvelle fiche article"
        ctx["page_subtitle"] = "Ajouter un matériel au catalogue Elo-Group"
        ctx["cancel_url"] = self.success_url
        return ctx

    def form_valid(self, form):
        messages.success(self.request, "Fiche article créée avec succès.")
        return super().form_valid(form)


class ArticleUpdateView(UpdateView):
    model = Article
    form_class = ArticleForm
    template_name = "articles/form.html"
    success_url = reverse_lazy("articles-liste")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = f"Modifier {self.object.designation}"
        ctx["cancel_url"] = reverse_lazy("articles-detail", args=[self.object.pk])
        return ctx

    def form_valid(self, form):
        messages.success(self.request, "Fiche article mise à jour.")
        return super().form_valid(form)


@login_required
def article_supprimer(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if request.method == "POST":
        if "desactiver" in request.POST:
            article.actif = False
            article.save()
            messages.success(request, f"« {article.designation} » a été désactivé (il n'apparaîtra plus dans le catalogue actif, mais son historique est conservé).")
            return redirect("articles-liste")

        try:
            nom = article.designation
            article.delete()
            messages.success(request, f"« {nom} » a été supprimé définitivement.")
            return redirect("articles-liste")
        except ProtectedError:
            messages.error(
                request,
                f"Impossible de supprimer « {article.designation} » : il est référencé dans des mouvements, "
                "commandes, factures, inventaires ou affectations existants. Vous pouvez le désactiver à la place.",
            )
            return redirect("articles-supprimer", pk=article.pk)

    return render(request, "articles/confirmer_suppression.html", {"article": article})


class CategorieListView(ListView):
    model = Categorie
    template_name = "articles/categories_list.html"
    context_object_name = "categories"


class CategorieCreateView(CreateView):
    model = Categorie
    form_class = CategorieForm
    template_name = "generic_form.html"
    success_url = reverse_lazy("categories-liste")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Nouvelle catégorie"
        ctx["cancel_url"] = self.success_url
        return ctx
