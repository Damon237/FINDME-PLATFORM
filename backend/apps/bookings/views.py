from django.utils import timezone
from rest_framework import generics, permissions
from .models import Booking
from .serializers import BookingSerializer
from apps.notifications.tasks import send_sms_task

# List & Create bookings
class BookingListCreateView(generics.ListCreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Booking.objects.filter(user=self.request.user)
        filter_type = self.request.query_params.get('filter', None)
        if filter_type == 'upcoming':
            queryset = queryset.filter(booking_date__gte=timezone.now())
        elif filter_type == 'past':
            queryset = queryset.filter(booking_date__lt=timezone.now())
        return queryset

    def perform_create(self, serializer):
        booking = serializer.save(user=self.request.user)

        # Send SMS to client asynchronously
        client_message = f"Hi {booking.user.email}, your booking for {booking.service.title} on {booking.booking_date} is confirmed!"
        send_sms_task.delay(booking.user.phone_number, client_message)

        # Send SMS to provider asynchronously
        provider = booking.service.provider
        provider_message = f"Hi {provider.email}, you have a new booking for {booking.service.title} on {booking.booking_date} by {booking.user.email}."
        send_sms_task.delay(provider.phone_number, provider_message)


# Retrieve, update, delete bookings
class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

