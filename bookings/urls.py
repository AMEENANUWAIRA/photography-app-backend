from django.urls import path
from . import views

urlpatterns = [
    # User-side APIs
    path('bookings/', views.UserBookingListCreateAPIView.as_view(), name='booking-list-create'),
    path('bookings/<int:pk>/', views.UserBookingRetrieveUpdateDeleteAPIView.as_view(), name='booking-detail'),
    path('packages/', views.PackageListAPIView.as_view(), name='package-list'),
    path('clients/', views.ClientListCreateAPIView.as_view(), name='client-list-create'),
    path('clients/<int:pk>/', views.ClientRetrieveUpdateDestroyAPIView.as_view(), name='client-detail'),

    # Admin-side APIs
    path('admin/dashboard/', views.AdminDashboardAPIView.as_view(), name='admin-dashboard'),
    path('admin/bookings/', views.AdminBookingListCreateAPIView.as_view(), name='admin-bookings'),
    path('admin/bookings/<int:pk>/', views.AdminBookingRetrieveUpdateDeleteAPIView.as_view(), name='admin-booking-detail'),
    path('admin/clients/', views.AdminClientListAPIView.as_view(), name='admin-clients'),
    path('admin/clients/<int:pk>/', views.ClientRetrieveUpdateDestroyAPIView.as_view(), name='admin-client-detail'),
    path('admin/packages/', views.AdminPackageListAPIView.as_view(), name='admin-packages'),
    path('admin/packages/create/', views.AdminPackageCreateAPIView.as_view(), name='admin-packages-create'),
    path('admin/packages/<int:pk>/update/', views.AdminPackageUpdateAPIView.as_view(), name='admin-packages-update'),
    path('admin/packages/<int:pk>/delete/', views.AdminPackageDeleteAPIView.as_view(), name='admin-packages-delete'),
]