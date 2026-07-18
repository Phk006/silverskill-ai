from django.db import models

from services.models import Service


class ServiceRequest(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("contacted", "Contacted"),
        ("accepted", "Accepted"),
        ("declined", "Declined"),
    ]

    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name="requests")
    client_name = models.CharField(max_length=255)
    client_email = models.EmailField()
    message = models.TextField()
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.client_name} -> {self.service.title}"
