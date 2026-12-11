from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Portfolio Management"
admin.site.site_title = "Portfolio Management"
admin.site.index_title = "Manage website content"

urlpatterns = [
    # The REAL, authenticated Django admin lives here.
    path("management-portal/", admin.site.urls),
    path("projects/", include("projects.urls")),
    path("resume/", include("resume.urls")),
    path("contact/", include("contact.urls")),
    # Home, About and the decoy /admin-panel/ page.
    path("", include("core.urls")),
]

# Uploaded files are served by Django only during development.
# In production, serve MEDIA_ROOT with your web server (e.g. Nginx).
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
