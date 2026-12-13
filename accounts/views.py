from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import PasswordChangeView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.views.generic.edit import UpdateView

from .forms import ProfileForm
from .models import userinfo


class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = "registration/signup.html"


class CustomPasswordChangeView(PasswordChangeView):
    success_url = reverse_lazy("password_change_done")
    template_name = "registration/change_password.html"


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    form_class = ProfileForm
    template_name = "updateprofile.html"
    success_url = reverse_lazy("displaying")

    def get_object(self, queryset=None):
        profile, _ = userinfo.objects.get_or_create(user=self.request.user)
        return profile


@login_required
def displayprofile(request):
    userinfo.objects.get_or_create(user=request.user)
    return render(request, "displayprofile.html")


@login_required
def profile_view(request):
    profile, _ = userinfo.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "profile.html", {"form": form})
