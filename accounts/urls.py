from django.contrib.auth.views import LogoutView, PasswordChangeDoneView
from django.urls import path

from . import views

urlpatterns = [
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("profile/", views.profile_view, name="profile"),
    path("logout/", LogoutView.as_view(next_page="home"), name="logout"),
    path("dispaly", views.displayprofile, name="displaying"),
    path("updateprofile/", views.ProfileUpdateView.as_view(), name="updateprofile"),
    path("password/", views.CustomPasswordChangeView.as_view(), name="change_password"),
    path(
        "password/done/",
        PasswordChangeDoneView.as_view(template_name="registration/password_change_done.html"),
        name="password_change_done",
    ),
]
