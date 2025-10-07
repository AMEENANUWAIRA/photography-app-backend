from django.urls import path
from . import views

urlpatterns = [
    path('bookings/', views.BookingListCreateAPIView.as_view(), name='booking-list-create'),
    path('bookings/<int:pk>/', views.BookingRetrieveUpdateDeleteAPIView.as_view(), name='booking-detail'),
    path('packages/', views.PackageListAPIView.as_view(), name='package-list'),
    path('clients/', views.ClientListCreateAPIView.as_view(), name='client-list-create'),
]
