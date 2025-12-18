from rest_framework import serializers
from .models import CustomUser, Game, SquadRequest

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password', 'gamertag']
        extra_kwargs = {'password': {'write_only': True}}

    def validate_password(self, value):
        if len(value) < 6:
            raise serializers.ValidationError("La contraseña debe tener al menos 6 caracteres")
        return value
    
    def create(self, validated_data):
        user = CustomUser.objects.create_user(**validated_data)
        return user
    
class GameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Game
        fields = '__all__'

class SquadSerializer(serializers.ModelSerializer):
    gamertag = serializers.ReadOnlyField(source='user.gamertag')

    game_info = GameSerializer(source='game', read_only=True)

    class Meta:
        model = SquadRequest
        fields = [
            'id', 'gamertag', 'game', 'game_info',
            'rank_required', 'mic_required', 'description', 'created_at'
        ]
        read_only_fields = ['created_at']

    def validate_description(self, value):
        if len(value) < 10:
            raise serializers.ValidationError("La descripcion es muy corta")
        return value