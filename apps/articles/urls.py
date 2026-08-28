from rest_framework.routers import DefaultRouter
from .views import CategorieViewSet, ArticleViewSet

router = DefaultRouter()
router.register("categories", CategorieViewSet, basename="categorie")
router.register("articles", ArticleViewSet, basename="article")

urlpatterns = router.urls
