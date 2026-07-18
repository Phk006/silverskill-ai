from django.conf import settings
from django.db import models
from django.urls import reverse


class Service(models.Model):
    CATEGORY_CHOICES = [
        ("Finance", "Finance"),
        ("Teaching", "Teaching"),
        ("Consulting", "Consulting"),
        ("Engineering", "Engineering"),
        ("Mentoring", "Mentoring"),
        ("Business", "Business"),
        ("Other", "Other"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="services")
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("service_detail", kwargs={"pk": self.pk})
