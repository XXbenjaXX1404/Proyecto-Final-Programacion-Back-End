from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# Create your models here.
class CustomUser(AbstractUser):
    gamertag = models.CharField(max_length=50, unique=True)

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='customuser_set',
        blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='customuser_set',
        blank=True
    )

    def __str__(self):
        return self.gamertag
    
class Game(models.Model):
    nombre = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    cover_image = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.nombre
    
class SquadRequest(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    game = models.ForeignKey(Game, on_delete=models.CASCADE)

    rank_required = models.CharField(max_length=50)
    mic_required = models.BooleanField(default=False)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.gamertag} busca squad para {self.game.nombre}"
