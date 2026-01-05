from rest_framework import serializers

from ai.models.game_config import GameConfiguration


class GameConfigurationSerializer(serializers.ModelSerializer):
    class Meta:
        model = GameConfiguration
        fields = '__all__'
