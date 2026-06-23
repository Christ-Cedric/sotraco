from django.db import models
from transport.models import Bus, Ligne
from django.conf import settings

class Trajet(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.PROTECT)
    chauffeur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, limit_choices_to={'role': 'CHAUFFEUR'})
    ligne = models.ForeignKey(Ligne, on_delete=models.PROTECT)
    heure_debut = models.DateTimeField(auto_now_add=True)
    heure_fin = models.DateTimeField(null=True, blank=True)
    en_cours = models.BooleanField(default=True)
    
    def __str__(self):
        return f"Trajet {self.id} - Ligne {self.ligne.nom}"

class PositionGPS(models.Model):
    trajet = models.ForeignKey(Trajet, on_delete=models.CASCADE, related_name='positions')
    latitude = models.FloatField()
    longitude = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

class Incident(models.Model):
    trajet = models.ForeignKey(Trajet, on_delete=models.CASCADE)
    description = models.TextField()
    signale_par = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    date_signalement = models.DateTimeField(auto_now_add=True)
    resolu = models.BooleanField(default=False)
