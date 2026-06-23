from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError

class Abonnement(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='abonnements')
    type_abonnement = models.CharField(max_length=50)
    date_debut = models.DateTimeField()
    date_fin = models.DateTimeField()
    actif = models.BooleanField(default=True)
    
    def clean(self):
        if self.actif:
            active_subs = Abonnement.objects.filter(user=self.user, actif=True).exclude(pk=self.pk)
            if active_subs.exists():
                raise ValidationError("L'utilisateur possède déjà un abonnement actif.")

class Paiement(models.Model):
    abonnement = models.ForeignKey(Abonnement, on_delete=models.PROTECT, related_name='paiements')
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_paiement = models.DateTimeField(auto_now_add=True)
    reference_transaction = models.CharField(max_length=100, unique=True)
    statut = models.CharField(max_length=20, default='SUCCESS')
