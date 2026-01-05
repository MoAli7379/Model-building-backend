from rest_framework import viewsets


class FilteredModelParameterMixin:
    def get_queryset(self):
        # Filter the queryset to include only instances where the related ModelParameter's ai_model_id is null
        return self.queryset.filter(parameter__ai_model__isnull=True)
