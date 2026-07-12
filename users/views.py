from rest_framework.viewsets import ModelViewSet
from users.serializers import RoleSerialzier,PermissionsSerializer, VendorProfileSerializer, CustomerProfileSerializer
from users.models import Role,Permission,VendorProfile, CustomerProfile


class RoleViewSet(ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerialzier
    

class PermissionViewSet(ModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionsSerializer
    


class VendorProfileViewSet(ModelViewSet):
    queryset = VendorProfile.objects.all()
    serializer_class = VendorProfileSerializer
    
    
class CustomerProfileViewSet(ModelViewSet):
    queryset = CustomerProfile.objects.all()
    serializer_class = CustomerProfileSerializer