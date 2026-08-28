from django.contrib import admin
from .models import Depot, Stock


@admin.register(Depot)
class DepotAdmin(admin.ModelAdmin):
    list_display = ("nom", "responsable", "actif")
    search_fields = ("nom",)


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ("article", "depot", "quantite", "niveau", "date_maj")
    list_filter = ("depot",)
    search_fields = ("article__designation", "article__reference")
