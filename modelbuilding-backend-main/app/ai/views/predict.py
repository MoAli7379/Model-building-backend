from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import numpy as np
import joblib
from io import BytesIO
from ai.models import AIModel, CurrentAIModel
import json

@csrf_exempt
def predict_best_move(request):
    if request.method == 'POST':
        try:
            body_unicode = request.body.decode('utf-8')
            body_data = json.loads(body_unicode)
            data = body_data.get('features')
            player = body_data.get('player')

            if not data:
                return JsonResponse({'error': 'No features provided'}, status=400)
            if not player:
                return JsonResponse({'error': 'No player specified'}, status=400)

            # Log the received data for debugging
            print(f"Received features: {data}")
            print(f"Player: {player}")

            # Determine model ID based on player color
            model_id = 1 if player.lower() == 'white' else 2

            # Load the current model
            current_model_instance = get_object_or_404(CurrentAIModel, pk=model_id)
            model_instance = current_model_instance.ai_model
            model_data = BytesIO(model_instance.model_data)
            model = joblib.load(model_data)

            features = np.array(data)
            predictions = model.predict(features)
            best_move_index = int(np.argmax(predictions))  # Convert np.int64 to Python int
            best_move = data[best_move_index]
            print(f"Best move: {best_move}")
            print(f"Prediction: {best_move_index}")

            return JsonResponse({'best_move': best_move, 'best_move_index': best_move_index})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return JsonResponse({'error': 'Invalid request method'}, status=405)
