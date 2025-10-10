from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from .models import Booking, Package, Client
from .serializers import (
    BookingSerializer,
    BookingSerializerAdmin,
    ClientDetailSerializer,
    ClientSerializer,
    PackageSerializer,
    ClientUpdateSerializer,
)

# =======================
# User Booking Views
# =======================
class UserBookingListCreateAPIView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = super().get_queryset()
        client_id = self.request.query_params.get('client_id')
        if client_id:
            queryset = queryset.filter(client__id=client_id)
        return queryset


class UserBookingRetrieveUpdateDeleteAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.AllowAny]

# =======================
# Admin Booking Views
# =======================
class AdminBookingListCreateAPIView(generics.ListCreateAPIView):
    queryset = Booking.objects.all().order_by('-event_date')
    serializer_class = BookingSerializerAdmin
    permission_classes = [permissions.AllowAny]

class AdminBookingRetrieveUpdateDeleteAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializerAdmin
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

class ClientRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Client.objects.all()
    permission_classes = [permissions.AllowAny]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return ClientUpdateSerializer
        return ClientDetailSerializer

# =======================
# Admin Dashboard
# =======================
class AdminDashboardAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        recent_bookings_qs = Booking.objects.all().order_by('-event_date')[:5]
        recent_bookings = BookingSerializerAdmin(recent_bookings_qs, many=True).data

        total_bookings = Booking.objects.count()
        active_bookings = Booking.objects.filter(status='Confirmed').count()
        total_revenue = Booking.objects.filter(status='Confirmed').aggregate(total=Sum('total_amount'))['total'] or 0
        total_clients = Client.objects.count()

        packages_sold = {
            package.name.lower(): Booking.objects.filter(package=package, status='Confirmed').count()
            for package in Package.objects.all()
        }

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
# Admin Clients
# =======================
class AdminClientListAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        clients = Client.objects.all().order_by('-id')
        serializer = ClientSerializer(clients, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# =======================
# Admin Packages
# =======================
class AdminPackageListAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        packages = Package.objects.all()
        serializer = PackageSerializer(packages, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class AdminPackageCreateAPIView(generics.CreateAPIView):
    queryset = Package.objects.all()
    serializer_class = PackageSerializer
    permission_classes = [permissions.AllowAny]

class AdminPackageUpdateAPIView(generics.UpdateAPIView):
    queryset = Package.objects.all()
    serializer_class = PackageSerializer
    permission_classes = [permissions.AllowAny]

class AdminPackageDeleteAPIView(generics.DestroyAPIView):
    queryset = Package.objects.all()
    serializer_class = PackageSerializer
    permission_classes = [permissions.AllowAny]