from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('USAGER', 'Usager'),
        ('CHAUFFEUR', 'Chauffeur'),
        ('ADMIN', 'Administrateur'),
    )
    role = models.CharField(max_length=15, choices=ROLE_CHOICES, default='USAGER')
    phone_number = models.CharField(max_length=20, unique=True, null=True, blank=True)
    
    def __str__(self):
        return f"{self.username} ({self.role})"
