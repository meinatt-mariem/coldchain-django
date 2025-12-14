from django.urls import path
from .api import MeasurementListCreate, latest_measurement

urlpatterns = [
    path("measurements/", MeasurementListCreate.as_view(), name="measurements_list_create"),
    path("measurements/latest/", latest_measurement, name="measurements_latest"),
]
