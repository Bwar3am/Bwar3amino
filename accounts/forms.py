from django import forms

from .models import userinfo


class ProfileForm(forms.ModelForm):
    class Meta:
        model = userinfo
        fields = ("job", "country", "city", "bio", "profile_image")
        labels = {"profile_image": "Profile picture"}
        widgets = {"profile_image": forms.FileInput(attrs={"accept": "image/*"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.required = False
