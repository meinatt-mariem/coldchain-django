from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # Front HTML
    path("", include("frontend.urls")),

    # API
    path("api/", include("measurements.urls")),
    path("api/", include("alerts.urls")),
    path("api/", include("accounts.urls")),
]
