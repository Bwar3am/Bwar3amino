from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("content/<int:pk>", views.content, name="content"),
    path("write/", views.edit_post, name="write"),
    path("content/<int:pk>/edit", views.edit_post, name="edit_post"),
]
