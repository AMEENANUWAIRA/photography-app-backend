from rest_framework import serializers
from .models import Booking, Package, Client
from django.db.models import Sum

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
            'id',
            'client_id',
            'name',
            'email',
            'phone',
            'whatsapp',       # Added
            'homeAddress',    # Added
            'notes',          # Added
            'location',
            'status',
            'created_at',
            'updated_at',
            'totalBookings',
            'totalSpent',
            'lastBooking',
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
    """Use this serializer for updating clients (PUT/PATCH)"""
    class Meta:
        model = Client
        fields = [
            'name',
            'email',
            'phone',
            'whatsapp',       # Added
            'homeAddress',    # Added
            'notes',          # Added
            'location',
            'status',
        ]



# ---------------------------
# Package Serializer
# ---------------------------
class PackageSerializer(serializers.ModelSerializer):
    bookings_count = serializers.IntegerField(source='bookings_count', read_only=True)
    total_revenue = serializers.DecimalField(source='total_revenue', max_digits=12, decimal_places=2, read_only=True)

    class Meta:
        model = Package
        fields = [
            'id',
            'name',
            'description',
            'status',
            'base_price',
            'album_price',
            'extra_hour_price',
            'photographer_price',
            'cinematographer_price',
            'budget_range',
            'key_features',
            'created_at',
            'updated_at',
            'bookings_count',
            'total_revenue',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'bookings_count', 'total_revenue']


# ---------------------------
# Booking Serializer
# ---------------------------
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = [
            'id',
            'booking_id',
            'client',
            'package',
            'event_date',
            'event_location',
            'guest_range',
            'budget_range',
            'event_type',
            'main_functions',
            'additional_functions',
            'total_amount',
            'paid_amount',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'booking_id', 'created_at', 'updated_at']
