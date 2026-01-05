from django.db import models

from ai.models.base import AbstractModelBase


class CSVFile(AbstractModelBase):
    name = models.CharField(max_length=50, null=True)
    file = models.FileField(upload_to='csv_files/')
    uploaded_at = models.DateTimeField(auto_now_add=True)


