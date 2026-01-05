from rest_framework import viewsets

from .mixins import FilteredModelParameterMixin
from ..models.algorithms import AIModel, ModelParameter, LinearRegressionModel, PolynomialRegressionModel, \
    EnsembleModel, RidgeRegressionModel, LassoRegressionModel, ElasticNetModel, DecisionTreeModel, SVRModel, \
    RandomForestModel
from ..serializers.algorithms import AIModelSerializer, ModelParameterSerializer, LinearRegressionSerializer, \
    PolynomialRegressionSerializer, EnsembleModelSerializer, RidgeRegressionSerializer, LassoRegressionSerializer, \
    ElasticNetSerializer, DecisionTreeSerializer, SVRSerializer, RandomForestSerializer

__all__ = [
    "AIModelViewSet",
    "ModelParameterViewSet",
    "LinearRegressionViewSet",
    "PolynomialRegressionViewSet",
    "RidgeRegressionViewSet",
    "LassoRegressionViewSet",
    "ElasticNetViewSet",
    "DecisionTreeViewSet",
    "SVRViewSet",
    "EnsembleModelViewSet",
    "RandomForestViewSet",
]


class AIModelViewSet(viewsets.ModelViewSet):
    queryset = AIModel.objects.all()
    serializer_class = AIModelSerializer


class ModelParameterViewSet(viewsets.ModelViewSet):
    queryset = ModelParameter.objects.all()
    serializer_class = ModelParameterSerializer


class LinearRegressionViewSet(FilteredModelParameterMixin, viewsets.ModelViewSet):
    queryset = LinearRegressionModel.objects.all()
    serializer_class = LinearRegressionSerializer


class PolynomialRegressionViewSet(FilteredModelParameterMixin, viewsets.ModelViewSet):
    queryset = PolynomialRegressionModel.objects.all()
    serializer_class = PolynomialRegressionSerializer


class RidgeRegressionViewSet(FilteredModelParameterMixin, viewsets.ModelViewSet):
    queryset = RidgeRegressionModel.objects.all()
    serializer_class = RidgeRegressionSerializer


class LassoRegressionViewSet(FilteredModelParameterMixin, viewsets.ModelViewSet):
    queryset = LassoRegressionModel.objects.all()
    serializer_class = LassoRegressionSerializer


class ElasticNetViewSet(FilteredModelParameterMixin, viewsets.ModelViewSet):
    queryset = ElasticNetModel.objects.all()
    serializer_class = ElasticNetSerializer


class DecisionTreeViewSet(FilteredModelParameterMixin, viewsets.ModelViewSet):
    queryset = DecisionTreeModel.objects.all()
    serializer_class = DecisionTreeSerializer


class RandomForestViewSet(FilteredModelParameterMixin, viewsets.ModelViewSet):
    queryset = RandomForestModel.objects.all()
    serializer_class = RandomForestSerializer


class SVRViewSet(FilteredModelParameterMixin, viewsets.ModelViewSet):
    queryset = SVRModel.objects.all()
    serializer_class = SVRSerializer


class EnsembleModelViewSet(FilteredModelParameterMixin, viewsets.ModelViewSet):
    queryset = EnsembleModel.objects.all()
    serializer_class = EnsembleModelSerializer
