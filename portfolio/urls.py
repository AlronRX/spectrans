from django.urls import path

from . import views

app_name = "portfolio"

urlpatterns = [
    path("", views.completed_works, name="completed_works"),
    path("vis/", views.vis_works, name="vis_works"),
]
