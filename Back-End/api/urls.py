from django.urls import path
from .views import RegisterView, GameListView, SquadListCreateView, SquadDetailView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='auth_register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('games/', GameListView.as_view(), name='game_list'),
    path('squads/', SquadListCreateView.as_view(), name='squad_list_create'),
    path('squads/<int:pk>/', SquadDetailView.as_view(), name='squad_delete')
]