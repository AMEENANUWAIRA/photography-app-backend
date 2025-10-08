from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from .models import Booking, Package, Client
from .serializers import (
    BookingSerializer,
    ClientDetailSerializer,
    ClientSerializer,
    PackageSerializer,
    ClientUpdateSerializer,  # new serializer for updates
)

# =======================
# Booking Views
# =======================
class BookingListCreateAPIView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.AllowAny]  # Change to IsAuthenticated in production

    def get_queryset(self):
        queryset = super().get_queryset()
        client_id = self.request.query_params.get('client_id')
        if client_id:
            queryset = queryset.filter(client__id=client_id)
        return queryset


class BookingRetrieveUpdateDeleteAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.AllowAny]


# =======================
# Package Views
# =======================
class PackageListAPIView(generics.ListAPIView):
    queryset = Package.objects.all()
    serializer_class = PackageSerializer
    permission_classes = [permissions.AllowAny]


# =======================
# Client Views
# =======================
class ClientListCreateAPIView(generics.ListCreateAPIView):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer
    permission_classes = [permissions.AllowAny]


# =======================
# Admin Dashboard Views
# =======================
class AdminDashboardAPIView(APIView):
    permission_classes = [permissions.AllowAny]  # Change to IsAdminUser in production

    def get(self, request):
        # Recent bookings (latest 5)
        recent_bookings_qs = Booking.objects.all().order_by('-event_date')[:5]
        recent_bookings = BookingSerializer(recent_bookings_qs, many=True).data

        # Metrics
        total_bookings = Booking.objects.count()
        active_bookings = Booking.objects.filter(status='Confirmed').count()
        total_revenue = Booking.objects.filter(status='Confirmed').aggregate(total=Sum('total_amount'))['total'] or 0
        total_clients = Client.objects.count()

        # Packages sold count
        packages_sold = {}
        for package in Package.objects.all():
            packages_sold[package.name.lower()] = Booking.objects.filter(package=package, status='Confirmed').count()

        data = {
            "totalBookings": total_bookings,
            "activeBookings": active_bookings,
            "totalRevenue": total_revenue,
            "totalClients": total_clients,
            "packagesSold": packages_sold,
            "bookings": recent_bookings
        }

        return Response(data, status=status.HTTP_200_OK)


# =======================
# Admin Bookings
# =======================
class AdminBookingListAPIView(APIView):
    permission_classes = [permissions.AllowAny]  # Change to IsAdminUser in production

    def get(self, request):
        bookings = Booking.objects.all().order_by('-event_date')[:10]  # latest 10 bookings
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# =======================
# Admin Clients
# =======================
class AdminClientListAPIView(APIView):
    permission_classes = [permissions.AllowAny]  # Change to IsAdminUser in production

    def get(self, request):
        clients = Client.objects.all().order_by('-id')
        serializer = ClientSerializer(clients, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class ClientRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Client.objects.all()
    permission_classes = [permissions.AllowAny]
    
    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return ClientUpdateSerializer
        return ClientDetailSerializer

# =======================
# Admin Packages
# =======================
class AdminPackageListAPIView(APIView):
    permission_classes = [permissions.AllowAny]  # Change to IsAdminUser in production

    def get(self, request):
        packages = Package.objects.all()
        serializer = PackageSerializer(packages, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class AdminPackageCreateAPIView(generics.CreateAPIView):
    queryset = Package.objects.all()
    serializer_class = PackageSerializer
    permission_classes = [permissions.AllowAny]  # Change to IsAdminUser in production


class AdminPackageUpdateAPIView(generics.UpdateAPIView):
    queryset = Package.objects.all()
    serializer_class = PackageSerializer
    permission_classes = [permissions.AllowAny]  # Change to IsAdminUser in production


class AdminPackageDeleteAPIView(generics.DestroyAPIView):
    queryset = Package.objects.all()
    serializer_class = PackageSerializer
    permission_classes = [permissions.AllowAny]  # Change to IsAdminUser in production
