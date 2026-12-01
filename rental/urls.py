"""Root URL configuration for EasyRent Django project."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from api.views import api_health

urlpatterns = [
    path("", api_health, name="root-health"),
    path("health/", api_health, name="health"),
    path("admin/", admin.site.urls),
    path("api/", include("api.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
