from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    is_retiree = forms.BooleanField(required=False, label="I am a retired professional")

    class Meta:
        model = User
        fields = ("username", "email", "is_retiree", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.is_retiree = self.cleaned_data["is_retiree"]
        if commit:
            user.save()
        return user
