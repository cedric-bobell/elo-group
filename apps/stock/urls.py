from rest_framework.routers import DefaultRouter
from .views import DepotViewSet, StockViewSet

router = DefaultRouter()
router.register("depots", DepotViewSet, basename="depot")
router.register("stocks", StockViewSet, basename="stock")

urlpatterns = router.urls
