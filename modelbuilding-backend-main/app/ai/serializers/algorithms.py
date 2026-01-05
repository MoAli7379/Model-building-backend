from rest_framework import serializers
from ..models import AIModel, ModelParameter
from ..models.algorithms import LinearRegressionModel, PolynomialRegressionModel, EnsembleModel, RidgeRegressionModel, \
    LassoRegressionModel, ElasticNetModel, DecisionTreeModel, SVRModel, RandomForestModel
from ..models.constants import MODEL_TYPE_CHOICES


class ModelParameterSerializer(serializers.ModelSerializer):
    class Meta:
        model = ModelParameter
        fields = [
            'pk',
            'param_name',
            'param_value',
            'ai_model'
        ]

    def validate(self, attrs):
        if self.instance:
            parameter_id = self.instance.id
        else:
            parameter_id = None

        linked_models = [
            LinearRegressionModel.objects.filter(parameter=parameter_id).exists(),
            PolynomialRegressionModel.objects.filter(parameter=parameter_id).exists(),
            RidgeRegressionModel.objects.filter(parameter=parameter_id).exists(),
            LassoRegressionModel.objects.filter(parameter=parameter_id).exists(),
            ElasticNetModel.objects.filter(parameter=parameter_id).exists(),
            DecisionTreeModel.objects.filter(parameter=parameter_id).exists(),
            SVRModel.objects.filter(parameter=parameter_id).exists(),
            EnsembleModel.objects.filter(parameter=parameter_id).exists(),
            RandomForestModel.objects.filter(parameter_id=parameter_id).exists(),
        ]

        if any(linked_models):
            raise serializers.ValidationError("This parameter is already linked to another model.")

        return attrs


class AIModelSerializer(serializers.ModelSerializer):
    parameters = ModelParameterSerializer(read_only=True)

    model_type = serializers.ChoiceField(choices=MODEL_TYPE_CHOICES)

    class Meta:
        model = AIModel
        fields = [
            'id',
            'name',
            'model_type',
            'parameters',
            'model_data',
            'accuracy',
            'created_at',
            'updated_at',
            'is_active',
        ]

    def create(self, validated_data):
        ai_model = AIModel.objects.create(**validated_data)
        return ai_model

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation.pop('model_data', None)
        return representation


class LinearRegressionSerializer(serializers.ModelSerializer):
    parameter = ModelParameterSerializer(read_only=True)

    class Meta:
        model = LinearRegressionModel
        fields = '__all__'


class PolynomialRegressionSerializer(serializers.ModelSerializer):
    parameter = ModelParameterSerializer(read_only=True)

    class Meta:
        model = PolynomialRegressionModel
        fields = '__all__'


class RidgeRegressionSerializer(serializers.ModelSerializer):
    parameter = ModelParameterSerializer(read_only=True)

    class Meta:
        model = RidgeRegressionModel
        fields = '__all__'


class LassoRegressionSerializer(serializers.ModelSerializer):
    parameter = ModelParameterSerializer(read_only=True)

    class Meta:
        model = LassoRegressionModel
        fields = '__all__'


class ElasticNetSerializer(serializers.ModelSerializer):
    parameter = ModelParameterSerializer(read_only=True)

    class Meta:
        model = ElasticNetModel
        fields = '__all__'


class DecisionTreeSerializer(serializers.ModelSerializer):
    parameter = ModelParameterSerializer(read_only=True)

    class Meta:
        model = DecisionTreeModel
        fields = '__all__'


class RandomForestSerializer(serializers.ModelSerializer):
    parameter = ModelParameterSerializer(read_only=True)

    class Meta:
        model = RandomForestModel
        fields = '__all__'


class SVRSerializer(serializers.ModelSerializer):
    parameter = ModelParameterSerializer(read_only=True)

    class Meta:
        model = SVRModel
        fields = '__all__'


class EnsembleModelSerializer(serializers.ModelSerializer):
    parameter = ModelParameterSerializer(read_only=True)

    class Meta:
        model = EnsembleModel
        fields = '__all__'
