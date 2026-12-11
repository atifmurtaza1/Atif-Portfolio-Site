from django.urls import path

from . import views

app_name = "resume"

urlpatterns = [
    path("", views.resume_page, name="page"),
    path("download/", views.resume_download, name="download"),
]
