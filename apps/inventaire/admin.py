from django.contrib import admin
from .models import Inventaire, LigneInventaire


class LigneInventaireInline(admin.TabularInline):
    model = LigneInventaire
    extra = 1


@admin.register(Inventaire)
class InventaireAdmin(admin.ModelAdmin):
    list_display = ("numero", "depot", "statut", "date_inventaire", "realise_par")
    list_filter = ("statut", "depot")
    inlines = [LigneInventaireInline]
    actions = ["valider_selection"]

    @admin.action(description="Valider l'inventaire (ajuste le stock)")
    def valider_selection(self, request, queryset):
        for inv in queryset:
            inv.valider(utilisateur=request.user)
