from rest_framework_nested import routers
from django.urls import path, include
from . import views
from users.views import RoleViewSet


# Create a router and register our viewsets with it.
router = routers.SimpleRouter()


router.register('roles',RoleViewSet, basename='user-role')






urlpatterns = [
    path('', include(router.urls)),
]