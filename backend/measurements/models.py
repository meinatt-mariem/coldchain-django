from django.db import models

class Measurement(models.Model):
    temp = models.FloatField()
    hum  = models.FloatField()
    dt   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-dt']

    def __str__(self):
        return f"{self.dt:%Y-%m-%d %H:%M:%S} | T={self.temp}°C H={self.hum}%"
