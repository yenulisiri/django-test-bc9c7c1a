from rest_framework import generics
from rest_framework import permissions
from .models import Calculation
from .serializers import CalculationSerializer

class CalculationListCreateAPIView(generics.ListCreateAPIView):
    queryset = Calculation.objects.all().order_by('-timestamp')
    serializer_class = CalculationSerializer
    permission_classes = [permissions.AllowAny] # Or IsAuthenticated, IsAdminUser, etc.

class CalculationRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Calculation.objects.all()
    serializer_class = CalculationSerializer
    permission_classes = [permissions.AllowAny] # Or IsAuthenticated, IsAdminUser, etc.