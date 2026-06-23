from django.db import models

class Ligne(models.Model):
    nom = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.nom

class Arret(models.Model):
    nom = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    
    def __str__(self):
        return self.nom


class Passage(models.Model):
    ligne = models.ForeignKey(Ligne, on_delete=models.CASCADE, related_name='passages')
    arret = models.ForeignKey(Arret, on_delete=models.CASCADE, related_name='passages')
    ordre = models.PositiveIntegerField()
    
    class Meta:
        ordering = ['ligne', 'ordre']
        unique_together = ('ligne', 'ordre')

class Bus(models.Model):
    immatriculation = models.CharField(max_length=20, unique=True)
    capacite = models.PositiveIntegerField()
    en_service = models.BooleanField(default=True)
    
    def __str__(self):
        return self.immatriculation
