from rest_framework import serializers
from .models import Trajet, PositionGPS, Incident

class TrajetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trajet
        fields = '__all__'

class PositionGPSSerializer(serializers.ModelSerializer):
    class Meta:
        model = PositionGPS
        fields = '__all__'

class IncidentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Incident
        fields = '__all__'
