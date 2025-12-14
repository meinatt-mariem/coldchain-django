from django.contrib import admin
from .models import Alert

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "measurement",
        "current_assignee",
        "status",
        "counter",
        "created_at",
    )
    list_filter = ("status",)
