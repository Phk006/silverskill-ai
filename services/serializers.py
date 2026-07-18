from rest_framework import serializers

from .models import Service


class ServiceSerializer(serializers.ModelSerializer):
    expert = serializers.CharField(source="user.username", read_only=True)
    profession = serializers.CharField(source="user.profile.profession", read_only=True)

    class Meta:
        model = Service
        fields = ("id", "title", "description", "price", "category", "expert", "profession", "created_at")
