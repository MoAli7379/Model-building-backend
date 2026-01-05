from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework import viewsets

from ..models import CSVFile
from ..serializers import CSVFileSerializer


class CSVFileViewSet(viewsets.ModelViewSet):
    queryset = CSVFile.objects.all()
    parser_classes = (MultiPartParser, FormParser)
    serializer_class = CSVFileSerializer
    filter_operations = {
        'name': (str, 'name'),
        'file': (str, 'file'),
        'uploaded_at': (str, 'uploaded_at'),
    }


class FileUploadView(APIView):
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        file_serializer = CSVFileSerializer(data=request.data)
        if file_serializer.is_valid():
            file_serializer.save()
            return Response(file_serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(file_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
