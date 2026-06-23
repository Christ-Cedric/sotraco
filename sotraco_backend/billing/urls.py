from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AbonnementViewSet, PaiementViewSet

router = DefaultRouter()
router.register(r'abonnements', AbonnementViewSet)
router.register(r'paiements', PaiementViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
