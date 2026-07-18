from django.contrib import admin

from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "profession", "experience_years", "location", "is_approved", "created_at")
    list_filter = ("is_approved", "created_at")
    search_fields = ("user__username", "profession", "skills", "location")
    actions = ("approve_profiles",)

    @admin.action(description="Approve selected profiles")
    def approve_profiles(self, request, queryset):
        queryset.update(is_approved=True)
