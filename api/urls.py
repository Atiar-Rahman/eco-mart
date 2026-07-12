from rest_framework_nested import routers
from django.urls import path, include
from . import views
from users.views import RoleViewSet,PermissionViewSet, VendorProfileViewSet, CustomerProfileViewSet


# Create a router and register our viewsets with it.
router = routers.SimpleRouter()


router.register('roles',RoleViewSet, basename='user-role')
router.register('permissions', PermissionViewSet, basename='permissions')
router.register('vendor-profile',VendorProfileViewSet, basename='vendor-profile')
router.register('customer-profile',CustomerProfileViewSet, basename='customer-profile')




urlpatterns = [
    path('', include(router.urls)),
]