from django import forms

from .models import ServiceRequest


class ServiceRequestForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ("client_name", "client_email", "message")
        widgets = {
            "message": forms.Textarea(attrs={"rows": 5}),
        }
