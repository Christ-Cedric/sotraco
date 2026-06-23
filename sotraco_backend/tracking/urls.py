from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TrajetViewSet, PositionGPSViewSet, IncidentViewSet

router = DefaultRouter()
router.register(r'trajets', TrajetViewSet)
router.register(r'positions', PositionGPSViewSet)
router.register(r'incidents', IncidentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
