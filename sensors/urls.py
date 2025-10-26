from django.urls import path
from .views import SensorCreateAPIView, SensorUpdateAPIView, MeasurementCreateAPIView, SensorListAPIView, SensorDetailAPIView

urlpatterns = [
    path("sensors/", SensorListAPIView.as_view(), name="sensor-list"),
    path("sensors/create/", SensorCreateAPIView.as_view(), name="sensor-create"),
    path("sensors/<int:pk>/", SensorDetailAPIView.as_view(), name="sensor-detail"),
    path("sensors/<int:pk>/update/", SensorUpdateAPIView.as_view(), name="sensor-update"),
    path("measurements/create/", MeasurementCreateAPIView.as_view(), name="measurement-create"),
]
