from django.urls import path
from django.views.generic import TemplateView
from . import views

app_name = "core"

urlpatterns = [
    path("privacy/", TemplateView.as_view(template_name="core/privacy.html"), name="privacy"),
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("about/", views.about, name="about"),
    path("contacts/", views.contacts, name="contacts"),
]
