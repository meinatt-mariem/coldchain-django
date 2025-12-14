from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Measurement
from alerts.services import handle_measurement_alert

@receiver(post_save, sender=Measurement)
def measurement_created(sender, instance, created, **kwargs):
    if created:
        handle_measurement_alert(instance)
