from django.contrib import admin

from .models import ChatMessage


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ("session_id", "role", "intent", "created_at")
    list_filter = ("role", "intent", "created_at")
    search_fields = ("session_id", "message")
