from django import forms

from .models import userinfo


class ProfileForm(forms.ModelForm):
    class Meta:
        model = userinfo
        fields = ("job", "country", "city", "bio", "profile_image")
