from django.db.models.signals import pre_save
from django.dispatch import receiver
from . import ModelParameter, LinearRegressionModel, PolynomialRegressionModel, RidgeRegressionModel, \
    LassoRegressionModel, ElasticNetModel, DecisionTreeModel, SVRModel, EnsembleModel, RandomForestModel


def create_model_parameter(instance):
    if instance.parameter_id is None:
        instance.parameter = ModelParameter.objects.create()

@receiver(pre_save, sender=LinearRegressionModel)
def create_linear_regression_parameter(sender, instance, **kwargs):
    create_model_parameter(instance)

@receiver(pre_save, sender=PolynomialRegressionModel)
def create_polynomial_regression_parameter(sender, instance, **kwargs):
    create_model_parameter(instance)

@receiver(pre_save, sender=RidgeRegressionModel)
def create_ridge_regression_parameter(sender, instance, **kwargs):
    create_model_parameter(instance)

@receiver(pre_save, sender=LassoRegressionModel)
def create_lasso_regression_parameter(sender, instance, **kwargs):
    create_model_parameter(instance)

@receiver(pre_save, sender=ElasticNetModel)
def create_elastic_net_parameter(sender, instance, **kwargs):
    create_model_parameter(instance)

@receiver(pre_save, sender=DecisionTreeModel)
def create_decision_tree_parameter(sender, instance, **kwargs):
    create_model_parameter(instance)

@receiver(pre_save, sender=RandomForestModel)
def create_random_forest_parameter(sender, instance, **kwargs):
    create_model_parameter(instance)

@receiver(pre_save, sender=SVRModel)
def create_svr_parameter(sender, instance, **kwargs):
    create_model_parameter(instance)

@receiver(pre_save, sender=EnsembleModel)
def create_ensemble_model_parameter(sender, instance, **kwargs):
    create_model_parameter(instance)
