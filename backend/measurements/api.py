from rest_framework import generics
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Measurement
from .serializers import MeasurementSerializer

class MeasurementListCreate(generics.ListCreateAPIView):
    queryset = Measurement.objects.all()
    serializer_class = MeasurementSerializer

@api_view(['GET'])
def latest_measurement(request):
    last = Measurement.objects.order_by('-dt').first()
    if not last:
        return Response({"detail": "no data"}, status=404)
    return Response(MeasurementSerializer(last).data)
