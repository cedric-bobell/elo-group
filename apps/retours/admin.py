from django.contrib import admin
from .models import Retour


@admin.register(Retour)
class RetourAdmin(admin.ModelAdmin):
    list_display = ("numero", "type_retour", "article", "quantite", "statut", "date_retour")
    list_filter = ("type_retour", "statut")
    search_fields = ("numero", "motif")
    actions = ["valider_selection"]

    @admin.action(description="Valider le retour (met à jour le stock)")
    def valider_selection(self, request, queryset):
        for retour in queryset:
            retour.valider(utilisateur=request.user)
