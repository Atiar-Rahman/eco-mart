from rest_framework_nested import routers
from django.urls import path, include
from . import views

# Create a router and register our viewsets with it.
router = routers.SimpleRouter()







urlpatterns = [
    path('', include(router.urls)),
]