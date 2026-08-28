from rest_framework.routers import DefaultRouter
from .views import FournisseurViewSet, ClientViewSet

router = DefaultRouter()
router.register("fournisseurs", FournisseurViewSet, basename="fournisseur")
router.register("clients", ClientViewSet, basename="client")

urlpatterns = router.urls
