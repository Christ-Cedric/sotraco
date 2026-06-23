from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Ligne, Arret, Passage, Bus
from .serializers import LigneSerializer, ArretSerializer, PassageSerializer, BusSerializer

class LigneViewSet(viewsets.ModelViewSet):
    queryset = Ligne.objects.all()
    serializer_class = LigneSerializer

    @action(detail=True, methods=['get'])
    def itinerary(self, request, pk=None):
        ligne = self.get_object()
        passages = ligne.passages.all().order_by('ordre')
        serializer = PassageSerializer(passages, many=True)
        return Response(serializer.data)

class ArretViewSet(viewsets.ModelViewSet):
    queryset = Arret.objects.all()
    serializer_class = ArretSerializer

class PassageViewSet(viewsets.ModelViewSet):
    queryset = Passage.objects.all()
    serializer_class = PassageSerializer

class BusViewSet(viewsets.ModelViewSet):
    queryset = Bus.objects.all()
    serializer_class = BusSerializer
