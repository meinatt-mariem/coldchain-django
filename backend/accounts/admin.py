from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import Role, Profile

User = get_user_model()

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("name", "level")
    ordering = ("level",)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "manager", "phone", "telegram_chat_id")
    list_filter = ("role",)
    search_fields = ("user__username", "user__email")
