from rest_framework import serializers
from .models import Booking, Package, Client

# ---------------------------
# Client Serializers
# ---------------------------
class ClientSerializer(serializers.ModelSerializer):
    totalBookings = serializers.IntegerField(source='bookings_count', read_only=True)
    totalSpent = serializers.DecimalField(source='total_spent', max_digits=10, decimal_places=2, read_only=True)
    lastBooking = serializers.DateField(source='last_booking_date', read_only=True)

    class Meta:
        model = Client
        fields = [
            'id', 'client_id', 'name', 'email', 'phone', 'whatsapp',
            'homeAddress', 'notes', 'location', 'status', 'created_at', 'updated_at',
            'totalBookings', 'totalSpent', 'lastBooking'
        ]
        read_only_fields = [
            'id', 'client_id', 'created_at', 'updated_at',
            'totalBookings', 'totalSpent', 'lastBooking'
        ]

class ClientDetailSerializer(ClientSerializer):
    bookingHistory = serializers.SerializerMethodField()

    class Meta(ClientSerializer.Meta):
        fields = ClientSerializer.Meta.fields + ['bookingHistory']

    def get_bookingHistory(self, obj):
        return [
            {
                "id": b.id,
                "booking_id": b.booking_id,
                "eventName": b.event_type,
                "eventDate": b.event_date,
                "packageName": b.package.name if b.package else None,
                "totalAmount": b.total_amount,
                "status": b.status,
            }
            for b in obj.bookings.all().order_by('-event_date')
        ]

class ClientUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = [
            'name', 'email', 'phone', 'whatsapp',
            'homeAddress', 'notes', 'location', 'status'
        ]

# ---------------------------
# Package Serializer
# ---------------------------
class PackageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Package
        fields = '__all__'

# ---------------------------
# Booking Serializer
# ---------------------------
# User-side serializer: users can only update their own fields
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

# Admin-side serializer: can update client and package
class BookingSerializerAdmin(serializers.ModelSerializer):
    client = ClientSerializer(read_only=True)
    package = PackageSerializer(read_only=True)

    client_id = serializers.PrimaryKeyRelatedField(
        queryset=Client.objects.all(), source='client', write_only=True
    )
    package_id = serializers.PrimaryKeyRelatedField(
        queryset=Package.objects.all(), source='package', write_only=True
    )

    total_amount = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    paid_amount = serializers.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        model = Booking
        fields = [
            'id', 'booking_id', 'client', 'package',
            'client_id', 'package_id',
            'event_date', 'event_location', 'guest_range', 'budget_range',
            'event_type', 'total_amount', 'paid_amount', 'status'
        ]
