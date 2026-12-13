from django import forms

from .models import Comment, blog


class CommentForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = Comment
        fields = ("name", "email", "body")
        labels = {"body": "Comment"}
        widgets = {"body": forms.Textarea(attrs={"rows": 4, "dir": "auto"})}

    def clean_website(self):
        if self.cleaned_data["website"]:
            raise forms.ValidationError("Spam detected.")
        return ""


class PostForm(forms.ModelForm):
    class Meta:
        model = blog
        fields = ("title", "description", "body", "image")
        labels = {"body": "Text (Markdown)", "description": "Short summary", "image": "Cover image"}
        widgets = {
            "body": forms.Textarea(attrs={"rows": 18, "dir": "auto"}),
            "image": forms.FileInput(attrs={"accept": "image/*"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["title"].required = True
        self.fields["description"].required = False
        self.fields["image"].required = False
