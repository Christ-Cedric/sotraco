import uuid
from django.utils import timezone
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Abonnement, Paiement
from .serializers import AbonnementSerializer, PaiementSerializer

class AbonnementViewSet(viewsets.ModelViewSet):
    queryset = Abonnement.objects.all()
    serializer_class = AbonnementSerializer

    @action(detail=False, methods=['get'])
    def check_validity(self, request):
        user = request.user
        if not user.is_authenticated:
            return Response({'error': 'Non authentifié'}, status=status.HTTP_401_UNAUTHORIZED)
            
        abonnement = Abonnement.objects.filter(user=user, actif=True, date_fin__gte=timezone.now()).first()
        
        if abonnement:
            serializer = self.get_serializer(abonnement)
            return Response({'is_valid': True, 'abonnement': serializer.data})
        else:
            return Response({'is_valid': False, 'message': 'Aucun abonnement actif trouvé'})

class PaiementViewSet(viewsets.ModelViewSet):
    queryset = Paiement.objects.all()
    serializer_class = PaiementSerializer

    @action(detail=False, methods=['post'])
    def process_payment(self, request):
        user = request.user
        if not user.is_authenticated:
            return Response({'error': 'Non authentifié'}, status=status.HTTP_401_UNAUTHORIZED)
            
        type_abonnement = request.data.get('type_abonnement', 'Mensuel')
        montant = request.data.get('montant', '10000.00')
        
        # Simulation d'un paiement réussi avec une fausse référence
        fake_ref = f"TXN-{uuid.uuid4().hex[:10].upper()}"
        
        # Créer l'abonnement
        date_debut = timezone.now()
        date_fin = date_debut + timezone.timedelta(days=30)
        
        abonnement = Abonnement.objects.create(
            user=user,
            type_abonnement=type_abonnement,
            date_debut=date_debut,
            date_fin=date_fin,
            actif=True
        )
        
        # Enregistrer le paiement
        paiement = Paiement.objects.create(
            abonnement=abonnement,
            montant=montant,
            reference_transaction=fake_ref,
            statut='SUCCESS'
        )
        
        return Response({
            'status': 'Paiement réussi', 
            'transaction_reference': fake_ref,
            'abonnement_id': abonnement.id
        }, status=status.HTTP_201_CREATED)
