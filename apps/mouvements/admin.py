from django.contrib import admin
from .models import (
    BonCommande, LigneBonCommande, BonReception, LigneBonReception,
    BonLivraison, LigneBonLivraison, MouvementStock,
)


class LigneBonCommandeInline(admin.TabularInline):
    model = LigneBonCommande
    extra = 1


@admin.register(BonCommande)
class BonCommandeAdmin(admin.ModelAdmin):
    list_display = ("numero", "fournisseur", "statut", "date_commande", "date_livraison_prevue")
    list_filter = ("statut",)
    search_fields = ("numero",)
    inlines = [LigneBonCommandeInline]


class LigneBonReceptionInline(admin.TabularInline):
    model = LigneBonReception
    extra = 1


@admin.register(BonReception)
class BonReceptionAdmin(admin.ModelAdmin):
    list_display = ("numero", "fournisseur", "depot", "statut", "date_reception")
    list_filter = ("statut", "depot")
    search_fields = ("numero",)
    inlines = [LigneBonReceptionInline]
    actions = ["valider_selection"]

    @admin.action(description="Valider la réception (met à jour le stock)")
    def valider_selection(self, request, queryset):
        for reception in queryset:
            reception.valider(utilisateur=request.user)


class LigneBonLivraisonInline(admin.TabularInline):
    model = LigneBonLivraison
    extra = 1


@admin.register(BonLivraison)
class BonLivraisonAdmin(admin.ModelAdmin):
    list_display = ("numero", "client", "chantier", "depot", "statut", "date_livraison")
    list_filter = ("statut", "depot")
    search_fields = ("numero",)
    inlines = [LigneBonLivraisonInline]
    actions = ["valider_selection"]

    @admin.action(description="Valider la livraison (met à jour le stock)")
    def valider_selection(self, request, queryset):
        for livraison in queryset:
            livraison.valider(utilisateur=request.user)


@admin.register(MouvementStock)
class MouvementStockAdmin(admin.ModelAdmin):
    list_display = (
        "date_mouvement", "type_mouvement", "article", "depot",
        "quantite", "quantite_avant", "quantite_apres", "reference_document", "utilisateur",
    )
    list_filter = ("type_mouvement", "depot")
    search_fields = ("reference_document", "article__designation")
    date_hierarchy = "date_mouvement"
    readonly_fields = [f.name for f in MouvementStock._meta.fields]

    def has_add_permission(self, request):
        return False  # la traçabilité ne se crée que via valider()

    def has_change_permission(self, request, obj=None):
        return False
