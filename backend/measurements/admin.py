from django.contrib import admin
from .models import Measurement

@admin.register(Measurement)
class MeasurementAdmin(admin.ModelAdmin):
    list_display = ("dt", "temp", "hum")
    list_filter = ("dt",)
    search_fields = ("dt",)
