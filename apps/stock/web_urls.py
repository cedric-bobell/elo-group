from django.urls import path
from . import pages

urlpatterns = [
    path("depots/", pages.DepotListView.as_view(), name="depots-liste"),
    path("depots/nouveau/", pages.DepotCreateView.as_view(), name="depots-creer"),
    path("stock/", pages.StockListView.as_view(), name="stock-liste"),
]
