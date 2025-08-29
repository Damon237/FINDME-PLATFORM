from rest_framework import generics, permissions
from .models import Service
from .serializers import ServiceSerializer

class ServiceListCreateView(generics.ListCreateAPIView):
    """
    GET: List all services
    POST: Create a new service (provider is automatically set to request.user)
    """
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(provider=self.request.user)

class ServiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: Retrieve service details
    PUT/PATCH: Update service (only provider)
    DELETE: Delete service (only provider)
    """
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_update(self, serializer):
        # Ensure provider stays as request.user
        serializer.save(provider=self.request.user)

    def get_queryset(self):
        """
        Allow everyone to view all services,
        but restrict update/delete to the provider
        """
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return Service.objects.filter(provider=self.request.user)
        return Service.objects.all()
    
class MyServicesListView(generics.ListAPIView):
    """
    GET: List only services of the logged-in provider
    """
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Service.objects.filter(provider=self.request.user)