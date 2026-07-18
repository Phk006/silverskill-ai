from django.contrib import admin

from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "category", "price", "is_approved", "created_at")
    list_filter = ("category", "is_approved", "created_at")
    search_fields = ("title", "description", "user__username")
    actions = ("approve_services",)

    @admin.action(description="Approve selected services")
    def approve_services(self, request, queryset):
        queryset.update(is_approved=True)
