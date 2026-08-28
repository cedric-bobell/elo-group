from django.contrib import admin
from .models import Categorie, Article


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ("nom",)
    search_fields = ("nom",)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "reference", "designation", "categorie", "unite_mesure",
        "prix_achat", "prix_vente", "seuil_min", "seuil_max", "actif",
    )
    search_fields = ("reference", "designation")
    list_filter = ("categorie", "actif", "unite_mesure")
