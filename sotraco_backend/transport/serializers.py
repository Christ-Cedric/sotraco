from rest_framework import serializers
from .models import Ligne, Arret, Passage, Bus

class LigneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ligne
        fields = '__all__'

class ArretSerializer(serializers.ModelSerializer):
    class Meta:
        model = Arret
        fields = '__all__'

class PassageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Passage
        fields = '__all__'

class BusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bus
        fields = '__all__'
