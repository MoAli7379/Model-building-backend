from rest_framework import generics, status
from rest_framework.response import Response

from ai.models.game_config import GameConfiguration
from ai.serializers.game_config import GameConfigurationSerializer


class GameConfigurationView(generics.RetrieveUpdateAPIView):
    queryset = GameConfiguration.objects.all()
    serializer_class = GameConfigurationSerializer

    def get_object(self):
        # Assuming there is only one configuration row in the database
        return GameConfiguration.objects.first()

    def get(self, request, *args, **kwargs):
        config = self.get_object()
        serializer = self.get_serializer(config)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        config = self.get_object()
        serializer = self.get_serializer(config, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
