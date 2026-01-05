from django.urls import path
from rest_framework import routers

from .views import AIModelViewSet, ModelParameterViewSet, LinearRegressionViewSet, PolynomialRegressionViewSet, \
    RidgeRegressionViewSet, LassoRegressionViewSet, ElasticNetViewSet, DecisionTreeViewSet, SVRViewSet, \
    EnsembleModelViewSet, RandomForestViewSet
from .views.game_config import GameConfigurationView
from .views.predict import predict_best_move
from .views.train import TrainModelView
from .views.update_model import update_model

router = routers.SimpleRouter()

router.register(r"ai_models", AIModelViewSet, basename='ai_models')
router.register(r"model_parameters", ModelParameterViewSet)
router.register(r"linear_regression", LinearRegressionViewSet)
router.register(r"polynomial_regression", PolynomialRegressionViewSet)
router.register(r"ridge_regression", RidgeRegressionViewSet)
router.register(r"lasso_regression", LassoRegressionViewSet)
router.register(r"elastic_net", ElasticNetViewSet)
router.register(r"decision_tree", DecisionTreeViewSet)
router.register(r'random_forest', RandomForestViewSet)
router.register(r"svr", SVRViewSet)
router.register(r"ensemble_models", EnsembleModelViewSet)


urlpatterns = router.urls + [
    path('predict/', predict_best_move, name='predict_best_move'),
    path('train_model/', TrainModelView.as_view(), name='train_model'),
    path('update_model/', update_model, name='update_model'),
    path('config/', GameConfigurationView.as_view(), name='game-config'),
]
