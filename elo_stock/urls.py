from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),

    # Interface web (tableau de bord, pilotage des stocks)
    path("", include("apps.core.urls")),

    # Authentification (inscription, connexion, déconnexion)
    path("compte/", include("apps.accounts.urls")),

    # Pages web métier (formulaires, listes, détails) - distinctes de l'API
    path("", include("apps.articles.web_urls")),
    path("", include("apps.fournisseurs.web_urls")),
    path("", include("apps.stock.web_urls")),
    path("", include("apps.mouvements.web_urls")),
    path("", include("apps.inventaire.web_urls")),
    path("", include("apps.retours.web_urls")),
    path("", include("apps.facturation.web_urls")),
    path("", include("apps.chantiers.web_urls")),

    # API REST (utilisable par une appli mobile / front séparé)
    path("api/v1/", include("apps.fournisseurs.urls")),
    path("api/v1/", include("apps.articles.urls")),
    path("api/v1/", include("apps.stock.urls")),
    path("api/v1/", include("apps.chantiers.urls")),
    path("api/v1/", include("apps.mouvements.urls")),
    path("api/v1/", include("apps.inventaire.urls")),
    path("api/v1/", include("apps.facturation.urls")),
    path("api/v1/", include("apps.retours.urls")),

    # Authentification DRF navigable (utile en dev)
    path("api-auth/", include("rest_framework.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)