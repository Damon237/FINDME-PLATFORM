from django.urls import path
from .views import ServiceListCreateView, ServiceDetailView,MyServicesListView

urlpatterns = [
    path("", ServiceListCreateView.as_view(), name="service-list-create"),
    path("<int:pk>/", ServiceDetailView.as_view(), name="service-detail"),
path('my/', MyServicesListView.as_view(), name='my-services'),
]
