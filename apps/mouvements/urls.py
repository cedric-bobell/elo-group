from rest_framework.routers import DefaultRouter
from .views import BonCommandeViewSet, BonReceptionViewSet, BonLivraisonViewSet, MouvementStockViewSet

router = DefaultRouter()
router.register("bons-commande", BonCommandeViewSet, basename="bon-commande")
router.register("bons-reception", BonReceptionViewSet, basename="bon-reception")
router.register("bons-livraison", BonLivraisonViewSet, basename="bon-livraison")
router.register("mouvements-stock", MouvementStockViewSet, basename="mouvement-stock")

urlpatterns = router.urls
