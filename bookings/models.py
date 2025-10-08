from django.db import models
from django.db.models import Sum

# ---------------------------
# Client Model
# ---------------------------
class Client(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'Active', 'Active'
        INACTIVE = 'Inactive', 'Inactive'
        VIP = 'VIP', 'VIP'

    client_id = models.CharField(max_length=20, unique=True, editable=False)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)

    # NEW FIELDS
    whatsapp = models.CharField(max_length=20, blank=True, null=True)
    homeAddress = models.TextField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.client_id:
            last_client = Client.objects.order_by('id').last()
            new_id = int(last_client.client_id.replace('CL','')) + 1 if last_client else 1
            self.client_id = f"CL{new_id:03d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.client_id} - {self.name}"

    @property
    def bookings_count(self):
        return self.bookings.count()

    @property
    def total_spent(self):
        return self.bookings.aggregate(total=Sum('total_amount'))['total'] or 0

    @property
    def last_booking_date(self):
        last_booking = self.bookings.order_by('-event_date').first()
        return last_booking.event_date if last_booking else None


# ---------------------------
# Package Model
# ---------------------------
class Package(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'Active', 'Active'
        INACTIVE = 'Inactive', 'Inactive'

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)

    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    album_price = models.DecimalField(max_digits=10, decimal_places=2)
    extra_hour_price = models.DecimalField(max_digits=10, decimal_places=2)
    photographer_price = models.DecimalField(max_digits=10, decimal_places=2)
    cinematographer_price = models.DecimalField(max_digits=10, decimal_places=2)

    budget_range = models.JSONField(default=list, blank=True)
    key_features = models.JSONField(default=list, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    @property
    def bookings_count(self):
        return self.bookings.count()

    @property
    def total_revenue(self):
        return self.bookings.aggregate(total=Sum('total_amount'))['total'] or 0

    @property
    def popularity_percent(self):
        from .models import Booking
        total_bookings = Booking.objects.count()
        return round((self.bookings_count / total_bookings) * 100, 1) if total_bookings > 0 else 0

# ---------------------------
# Booking Model
# ---------------------------
class Booking(models.Model):
    class EventType(models.TextChoices):
        WEDDING = 'Wedding', 'Wedding'
        ENGAGEMENT = 'Engagement', 'Engagement'
        RECEPTION = 'Reception', 'Reception'
        BIRTHDAY = 'Birthday', 'Birthday'
        WEDDING_RECEPTION = 'Wedding + Reception', 'Wedding + Reception'
        OTHER = 'Other', 'Other'

    class Status(models.TextChoices):
        CONFIRMED = 'Confirmed', 'Confirmed'
        PENDING = 'Pending', 'Pending'
        CANCELLED = 'Cancelled', 'Cancelled'

    booking_id = models.CharField(max_length=20, unique=True, editable=False)

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='bookings')
    package = models.ForeignKey(Package, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')

    event_date = models.DateField()
    event_location = models.CharField(max_length=255, blank=True)
    guest_range = models.CharField(max_length=50, blank=True)
    budget_range = models.CharField(max_length=50, blank=True)
    event_type = models.CharField(max_length=30, choices=EventType.choices, default=EventType.WEDDING)

    main_functions = models.JSONField(default=list, blank=True)
    additional_functions = models.JSONField(default=list, blank=True)

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            last_booking = Booking.objects.order_by('id').last()
            new_id = int(last_booking.booking_id.replace('BK','')) + 1 if last_booking else 1245
            self.booking_id = f"BK{new_id:06d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.client.name}"

    class EventType(models.TextChoices):
        WEDDING = 'Wedding', 'Wedding'
        ENGAGEMENT = 'Engagement', 'Engagement'
        RECEPTION = 'Reception', 'Reception'
        BIRTHDAY = 'Birthday', 'Birthday'
        WEDDING_RECEPTION = 'Wedding + Reception', 'Wedding + Reception'
        OTHER = 'Other', 'Other'

    class Status(models.TextChoices):
        CONFIRMED = 'Confirmed', 'Confirmed'
        PENDING = 'Pending', 'Pending'
        CANCELLED = 'Cancelled', 'Cancelled'

    booking_id = models.CharField(max_length=20, unique=True, editable=False)

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='bookings')
    package = models.ForeignKey(Package, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')

    event_date = models.DateField()
    event_type = models.CharField(max_length=30, choices=EventType.choices, default=EventType.WEDDING)

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            last_booking = Booking.objects.order_by('id').last()
            new_id = int(last_booking.booking_id.replace('BK','')) + 1 if last_booking else 1245
            self.booking_id = f"BK{new_id:06d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.client.name}"

