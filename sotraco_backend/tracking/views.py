from django.utils import timezone
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Trajet, PositionGPS, Incident
from .serializers import TrajetSerializer, PositionGPSSerializer, IncidentSerializer

class TrajetViewSet(viewsets.ModelViewSet):
    queryset = Trajet.objects.all()
    serializer_class = TrajetSerializer

    @action(detail=True, methods=['post'])
    def start_trip(self, request, pk=None):
        trajet = self.get_object()
        trajet.en_cours = True
        trajet.heure_debut = timezone.now()
        trajet.save()
        return Response({'status': 'Trajet démarré', 'heure_debut': trajet.heure_debut})

    @action(detail=True, methods=['post'])
    def end_trip(self, request, pk=None):
        trajet = self.get_object()
        trajet.en_cours = False
        trajet.heure_fin = timezone.now()
        trajet.save()
        return Response({'status': 'Trajet terminé', 'heure_fin': trajet.heure_fin})

    @action(detail=True, methods=['post'])
    def update_position(self, request, pk=None):
        trajet = self.get_object()
        if not trajet.en_cours:
            return Response({'error': 'Trajet non en cours'}, status=status.HTTP_400_BAD_REQUEST)
        
        latitude = request.data.get('latitude')
        longitude = request.data.get('longitude')
        
        if latitude is None or longitude is None:
            return Response({'error': 'latitude et longitude requises'}, status=status.HTTP_400_BAD_REQUEST)
            
        position = PositionGPS.objects.create(
            trajet=trajet,
            latitude=latitude,
            longitude=longitude
        )
        serializer = PositionGPSSerializer(position)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class PositionGPSViewSet(viewsets.ModelViewSet):
    queryset = PositionGPS.objects.all()
    serializer_class = PositionGPSSerializer

class IncidentViewSet(viewsets.ModelViewSet):
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer
