from rest_framework.routers import DefaultRouter
from .views import RetourViewSet

router = DefaultRouter()
router.register("retours", RetourViewSet, basename="retour")

urlpatterns = router.urls
