from django.apps import AppConfig

class MeasurementsConfig(AppConfig):
    name = "measurements"

    def ready(self):
        import measurements.signals
