from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LigneViewSet, ArretViewSet, PassageViewSet, BusViewSet

router = DefaultRouter()
router.register(r'lignes', LigneViewSet)
router.register(r'arrets', ArretViewSet)
router.register(r'passages', PassageViewSet)
router.register(r'bus', BusViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
