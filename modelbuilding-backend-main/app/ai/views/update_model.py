from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from ai.models import AIModel, CurrentAIModel
import json

@csrf_exempt
def update_model(request):
    if request.method == 'POST':
        try:
            body_unicode = request.body.decode('utf-8')
            body_data = json.loads(body_unicode)
            model_pk = body_data.get('model_pk')
            player = body_data.get('player')

            if not model_pk:
                return JsonResponse({'error': 'No model PK provided'}, status=400)

            # Fetch the AI model
            ai_model = get_object_or_404(AIModel, pk=model_pk)

            player_pk = 1 if player.lower() == 'white' else 2

            # Fetch or create the CurrentAIModel instance
            current_model_instance, created = CurrentAIModel.objects.get_or_create(pk=player_pk, defaults={'ai_model': ai_model})
            if not created:
                current_model_instance.ai_model = ai_model
                current_model_instance.save()

            return JsonResponse({'success': f'Current model updated to model with PK {model_pk}'}, status=200)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return JsonResponse({'error': 'Invalid request method'}, status=405)
