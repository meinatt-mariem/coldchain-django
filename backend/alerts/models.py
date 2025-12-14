from django.conf import settings
from django.db import models
from measurements.models import Measurement

class Alert(models.Model):
    STATUS_CHOICES = [
        ("OPEN", "Open"),
        ("ACK", "Acknowledged"),
        ("CLOSED", "Closed"),
    ]

    measurement = models.ForeignKey(
        Measurement,
        on_delete=models.CASCADE,
        related_name="alerts"
    )

    current_assignee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="assigned_alerts"
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="OPEN"
    )

    counter = models.PositiveIntegerField(default=1)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Alert #{self.id} -> {self.current_assignee} ({self.status})"
