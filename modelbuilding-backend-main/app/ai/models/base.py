from django.db import models
from django.utils import timezone


class AbstractModelBase(models.Model):
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    objects = models.Manager()

    class Meta:
        abstract = True
