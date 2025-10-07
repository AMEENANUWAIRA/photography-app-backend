from django.contrib import admin
from .models import Client, Package, Booking

admin.site.register(Client)
admin.site.register(Package)
admin.site.register(Booking)
