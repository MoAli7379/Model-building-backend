from django.db import models
from ..models.base import AbstractModelBase
from ..models.constants import PLAYER_TYPE_CHOICES


class GameConfiguration(AbstractModelBase):

    player_white = models.CharField(max_length=10, choices=PLAYER_TYPE_CHOICES, default='Player')
    player_black = models.CharField(max_length=10, choices=PLAYER_TYPE_CHOICES, default='Player')
    save_data = models.BooleanField(default=False)

    def __str__(self):
        return f"Black: {self.player_black} - White: {self.player_white}"
