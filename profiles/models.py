from django.conf import settings
from django.db import models
from django.urls import reverse


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    profession = models.CharField(max_length=255)
    experience_years = models.PositiveIntegerField()
    skills = models.TextField(help_text="Comma-separated skills work well for the MVP.")
    bio = models.TextField()
    location = models.CharField(max_length=120, blank=True)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.profession}"

    def get_absolute_url(self):
        return reverse("profile_detail", kwargs={"pk": self.pk})

    @property
    def skill_list(self):
        return [skill.strip() for skill in self.skills.split(",") if skill.strip()]
