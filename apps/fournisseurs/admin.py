from django.contrib import admin
from .models import Fournisseur, Client


@admin.register(Fournisseur)
class FournisseurAdmin(admin.ModelAdmin):
    list_display = ("nom", "telephone", "ville", "delai_livraison_jours", "actif")
    search_fields = ("nom", "email", "telephone")
    list_filter = ("actif", "ville")


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("nom", "type_client", "telephone", "ville", "actif")
    search_fields = ("nom", "email", "telephone")
    list_filter = ("actif", "type_client")
