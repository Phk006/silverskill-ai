from django import forms

from .models import Service


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ("title", "description", "price", "category")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
        }
