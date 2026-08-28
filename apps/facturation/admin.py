from django.contrib import admin
from .models import Facture, LigneFacture


class LigneFactureInline(admin.TabularInline):
    model = LigneFacture
    extra = 1


@admin.register(Facture)
class FactureAdmin(admin.ModelAdmin):
    list_display = ("numero", "client", "chantier", "statut", "date_facture", "date_echeance")
    list_filter = ("statut",)
    search_fields = ("numero",)
    inlines = [LigneFactureInline]
