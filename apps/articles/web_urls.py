from django.urls import path
from . import pages

urlpatterns = [
    path("materiels/", pages.ArticleListView.as_view(), name="articles-liste"),
    path("materiels/nouveau/", pages.ArticleCreateView.as_view(), name="articles-creer"),
    path("materiels/<int:pk>/", pages.ArticleDetailView.as_view(), name="articles-detail"),
    path("materiels/<int:pk>/modifier/", pages.ArticleUpdateView.as_view(), name="articles-modifier"),
    path("materiels/<int:pk>/supprimer/", pages.article_supprimer, name="articles-supprimer"),
    path("articles-stock-initial/<int:article_id>/", pages.article_stock_initial, name="articles-stock-initial"),

    path("categories/", pages.CategorieListView.as_view(), name="categories-liste"),
    path("categories/nouvelle/", pages.CategorieCreateView.as_view(), name="categories-creer"),
    path("categories/creer-ajax/", pages.categorie_creer_ajax, name="categories-creer-ajax"),
]
