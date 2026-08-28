from rest_framework.routers import DefaultRouter
from .views import ChantierViewSet, AffectationMaterielViewSet

router = DefaultRouter()
router.register("chantiers", ChantierViewSet, basename="chantier")
router.register("affectations-materiel", AffectationMaterielViewSet, basename="affectation-materiel")

urlpatterns = router.urls
