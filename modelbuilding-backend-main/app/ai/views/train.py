from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.management import call_command
from io import StringIO
import json


class TrainModelView(APIView):
    def post(self, request):
        csv_pks = request.data.get('csv_pks', [])
        model_param_pk = request.data.get('model_param_pk')
        model_type = request.data.get('model_type')
        name = request.data.get('name')

        if not csv_pks or not model_param_pk or not model_type or not name:
            return Response({'error': 'Missing required parameters'}, status=status.HTTP_400_BAD_REQUEST)

        out = StringIO()
        call_command('train', *csv_pks, model_param_pk, model_type, name, stdout=out)
        result = out.getvalue()

        return Response({'result': result}, status=status.HTTP_200_OK)
