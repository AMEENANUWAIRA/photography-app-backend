from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from bookings.views import PackageListAPIView

router = DefaultRouter()
router.register('packages', PackageListAPIView)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('bookings.urls')),
]