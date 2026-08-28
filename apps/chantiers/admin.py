from django.contrib import admin
from .models import Chantier, AffectationMateriel


class AffectationInline(admin.TabularInline):
    model = AffectationMateriel
    extra = 0


@admin.register(Chantier)
class ChantierAdmin(admin.ModelAdmin):
    list_display = ("code", "nom", "client", "statut", "date_debut", "date_fin_prevue")
    list_filter = ("statut",)
    search_fields = ("code", "nom")
    inlines = [AffectationInline]


@admin.register(AffectationMateriel)
class AffectationMaterielAdmin(admin.ModelAdmin):
    list_display = ("article", "chantier", "quantite", "statut", "date_affectation")
    list_filter = ("statut",)
