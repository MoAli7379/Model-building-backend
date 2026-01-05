from django.core.exceptions import ValidationError
from django.db import models

from ..models.base import AbstractModelBase
from ..models.constants import MODEL_TYPE_CHOICES

__all__ = [
    "AIModel",
    "ModelParameter",
    # "ModelFile",
    "LinearRegressionModel",
    "PolynomialRegressionModel",
    "RidgeRegressionModel",
    "LassoRegressionModel",
    "ElasticNetModel",
    "DecisionTreeModel",
    "SVRModel",
    "EnsembleModel",
    "CurrentAIModel",
    "RandomForestModel",

]


class AIModel(AbstractModelBase):
    name = models.CharField(max_length=255)
    model_type = models.CharField(max_length=255, choices=MODEL_TYPE_CHOICES)
    model_data = models.BinaryField()
    accuracy = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class ModelParameter(AbstractModelBase):
    ai_model = models.OneToOneField(AIModel, related_name='parameters', on_delete=models.CASCADE, null=True)
    param_name = models.CharField(max_length=255)
    param_value = models.CharField(max_length=255)
    validate_on_save = True

    def clean(self):
        if not self.pk or not self.validate_on_save:
            return  # Skip validation if the instance is not saved yet

        linked_models = [
            LinearRegressionModel.objects.filter(parameter=self).exists(),
            PolynomialRegressionModel.objects.filter(parameter=self).exists(),
            RidgeRegressionModel.objects.filter(parameter=self).exists(),
            LassoRegressionModel.objects.filter(parameter=self).exists(),
            ElasticNetModel.objects.filter(parameter=self).exists(),
            DecisionTreeModel.objects.filter(parameter=self).exists(),
            SVRModel.objects.filter(parameter=self).exists(),
            EnsembleModel.objects.filter(parameter=self).exists(),
            RandomForestModel.objects.filter(parameter=self).exists(),
        ]

        if any(linked_models):
            raise ValidationError("This parameter is already linked to another model.")

    def save(self, *args, **kwargs):
        self.clean()
        super(ModelParameter, self).save(*args, **kwargs)


class CurrentAIModel(AbstractModelBase):
    ai_model = models.OneToOneField(AIModel, on_delete=models.CASCADE)


# class ModelFile(AbstractModelBase):
#     ai_model = models.OneToOneField(AIModel, on_delete=models.CASCADE, related_name='model_file')
#     file = models.FileField(upload_to='model_files/')

class LinearRegressionModel(AbstractModelBase):
    name = models.CharField(max_length=100)
    intercept = models.BooleanField(default=True)
    normalize = models.BooleanField(default=False)
    parameter = models.OneToOneField(ModelParameter, on_delete=models.CASCADE)


class PolynomialRegressionModel(AbstractModelBase):
    name = models.CharField(max_length=100)
    degree = models.IntegerField(default=2)
    include_bias = models.BooleanField(default=True)
    interaction_only = models.BooleanField(default=False)
    parameter = models.OneToOneField(ModelParameter, on_delete=models.CASCADE)


class RidgeRegressionModel(AbstractModelBase):
    name = models.CharField(max_length=100)
    alpha = models.FloatField(default=1.0)
    solver = models.CharField(max_length=100, default='auto')
    parameter = models.OneToOneField(ModelParameter, on_delete=models.CASCADE)


class LassoRegressionModel(AbstractModelBase):
    name = models.CharField(max_length=100)
    alpha = models.FloatField(default=1.0)
    max_iter = models.IntegerField(default=1000)
    parameter = models.OneToOneField(ModelParameter, on_delete=models.CASCADE)


class ElasticNetModel(AbstractModelBase):
    name = models.CharField(max_length=100)
    alpha = models.FloatField(default=1.0)
    l1_ratio = models.FloatField(default=0.5)
    parameter = models.OneToOneField(ModelParameter, on_delete=models.CASCADE)


class DecisionTreeModel(AbstractModelBase):
    name = models.CharField(max_length=100)
    max_depth = models.IntegerField(null=True, blank=True)
    min_samples_split = models.IntegerField(default=2)
    parameter = models.OneToOneField(ModelParameter, on_delete=models.CASCADE)


class RandomForestModel(AbstractModelBase):
    name = models.CharField(max_length=100)
    n_estimators = models.IntegerField(default=100)
    max_depth = models.IntegerField(null=True, blank=True)
    parameter = models.OneToOneField(ModelParameter, on_delete=models.CASCADE)


class SVRModel(AbstractModelBase):
    name = models.CharField(max_length=100)
    kernel = models.CharField(max_length=100, default='rbf')
    degree = models.IntegerField(default=3)
    C = models.FloatField(default=1.0)
    epsilon = models.FloatField(default=0.1)
    parameter = models.OneToOneField(ModelParameter, on_delete=models.CASCADE)


class EnsembleModel(AbstractModelBase):
    name = models.CharField(max_length=100)
    method = models.CharField(max_length=100)  # 'bagging', 'random_forest', 'boosting'
    n_estimators = models.IntegerField(default=100)
    max_depth = models.IntegerField(null=True, blank=True)
    parameter = models.OneToOneField(ModelParameter, on_delete=models.CASCADE)
