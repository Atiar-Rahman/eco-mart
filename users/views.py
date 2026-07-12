from rest_framework.viewsets import ModelViewSet
from users.serializers import RoleSerialzier
from users.models import Role


class RoleViewSet(ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerialzier