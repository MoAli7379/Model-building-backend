from django.urls import path
from rest_framework import routers
# From unity_api/urls.py
from .views.csv import FileUploadView, CSVFileViewSet

router = routers.SimpleRouter()
router.register(r'csv_files', CSVFileViewSet, basename='csv_files')

urlpatterns = router.urls + [
    path('upload/', FileUploadView.as_view(), name='file-upload'),
]