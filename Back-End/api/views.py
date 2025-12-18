from django.shortcuts import render
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Game, SquadRequest, CustomUser
from .serializers import GameSerializer, SquadSerializer, UserSerializer
from .permissions import IsOwnerOrReadOnly

# Create your views here.
class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = UserSerializer

class GameListView(generics.ListAPIView):
    queryset = Game.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = GameSerializer

class SquadListCreateView(generics.ListCreateAPIView):
    serializer_class = SquadSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = SquadRequest.objects.all().order_by('-created_at')
        game_slug = self.request.query_params.get('game_slug')

        if game_slug:
            queryset = queryset.filter(game__slug = game_slug)
        
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

class SquadDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = SquadRequest.objects.all()
    serializer_class = SquadSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]