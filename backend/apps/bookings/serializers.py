from rest_framework import serializers
from .models import Booking
from apps.services.serializers import ServiceSerializer
from apps.services.models import Service

class BookingSerializer(serializers.ModelSerializer):
    service = ServiceSerializer(read_only=True)
    service_id = serializers.PrimaryKeyRelatedField(
        queryset=Service.objects.all(),
        source='service',
        write_only=True
    )

    class Meta:
        model = Booking
        fields = [
            "id",
            "service",
            "service_id",
            "booking_date",
            "status",
            "user",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["user", "created_at", "updated_at"]

