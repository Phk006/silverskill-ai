from django.contrib import admin

from .models import ServiceRequest


@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ("client_name", "client_email", "service", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("client_name", "client_email", "message", "service__title")
