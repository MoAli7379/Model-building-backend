from django.core.management.base import BaseCommand
import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet
from sklearn.tree import DecisionTreeRegressor
from sklearn.svm import SVR
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from io import BytesIO
import joblib

from ai.models import AIModel, ModelParameter, LinearRegressionModel, RidgeRegressionModel, LassoRegressionModel, \
    ElasticNetModel, DecisionTreeModel, SVRModel, EnsembleModel, PolynomialRegressionModel, RandomForestModel
from unity_api.models.csv import CSVFile

from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline


class Command(BaseCommand):
    help = 'Train a model from selected CSV files and model parameter PK'

    def add_arguments(self, parser):
        # Adding arguments to pass primary keys of CSV files and model parameters
        parser.add_argument('csv_pk', nargs='+', type=int)
        parser.add_argument('model_param_pk', type=int)
        parser.add_argument('model_type', type=str)
        parser.add_argument('name', type=str)

    def handle(self, *args, **options):
        dataframes = []

        for pk in options['csv_pk']:
            try:
                csv_file = CSVFile.objects.get(pk=pk)
                df = pd.read_csv(csv_file.file.path, header=None)  # Read CSV without header
                dataframes.append(df)
            except CSVFile.DoesNotExist:
                self.stdout.write(self.style.ERROR(f'CSVFile with pk {pk} does not exist.'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Error processing file {pk}: {str(e)}'))

        if not dataframes:
            self.stdout.write(self.style.ERROR('No valid CSV files found.'))
            return

        # Concatenate all dataframes
        concatenated_df = pd.concat(dataframes, ignore_index=True)

        # Check for NaN values and handle them
        if concatenated_df.isnull().any().any():
            print('NaN values found in the DataFrame. Handling them.')
            print(f'NaN values per column before handling: \n{concatenated_df.isnull().sum()}')

            # Option 1: Drop rows with NaN values
            concatenated_df.dropna(inplace=True)

            # Option 2: Fill NaN values with a specific value, e.g., mean
            # concatenated_df.fillna(concatenated_df.mean(), inplace=True)

            print(f'DataFrame shape after NaN handling: {concatenated_df.shape}')

        if concatenated_df.shape[0] == 0:
            print('No samples left after handling NaN values.')
            return

        X = concatenated_df.iloc[:, :-1]  # assuming last column is the target
        y = concatenated_df.iloc[:, -1]

        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Fetch Model Parameters
        try:
            model_parameter = ModelParameter.objects.get(pk=options['model_param_pk'])
        except ModelParameter.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'ModelParameter with pk {options["model_param_pk"]} does not exist.'))
            return

        # Fetch model-specific parameters and initialize the model
        model = self.get_model(options['model_type'], model_parameter)
        if model is None:
            self.stdout.write(self.style.ERROR(f'Unsupported model type: {options["model_type"]}'))
            return

        model.fit(X_train, y_train)

        # Evaluate the model
        score = model.score(X_test, y_test)
        print(f'Trained model with accuracy: {score:.2f}')

        # Train the model on the full dataset
        model.fit(X, y)

        # Save the model to the database
        self.save_model_to_db(model, options['name'], options['model_type'], model_parameter, score)

    def get_model(self, model_type, model_parameter):
        """Fetches and initializes the appropriate regression model."""
        if model_type == 'linear_regression':
            params = LinearRegressionModel.objects.get(parameter=model_parameter)
            return LinearRegression(
                fit_intercept=params.intercept,
            )

        elif model_type == 'polynomial_regression':
            params = PolynomialRegressionModel.objects.get(parameter=model_parameter)
            poly_features = PolynomialFeatures(
                degree=params.degree,
                include_bias=params.include_bias,
                interaction_only=params.interaction_only
            )
            # Combining PolynomialFeatures with LinearRegression
            return make_pipeline(poly_features, LinearRegression())

        elif model_type == 'ridge_regression':
            params = RidgeRegressionModel.objects.get(parameter=model_parameter)
            return Ridge(
                alpha=params.alpha,
                solver=params.solver
            )

        elif model_type == 'lasso_regression':
            params = LassoRegressionModel.objects.get(parameter=model_parameter)
            return Lasso(
                alpha=params.alpha,
                max_iter=params.max_iter
            )

        elif model_type == 'elastic_net':
            params = ElasticNetModel.objects.get(parameter=model_parameter)
            return ElasticNet(
                alpha=params.alpha,
                l1_ratio=params.l1_ratio
            )

        elif model_type == 'decision_tree':
            params = DecisionTreeModel.objects.get(parameter=model_parameter)
            max_depth = params.max_depth
            return DecisionTreeRegressor(
                max_depth=max_depth,
                min_samples_split=params.min_samples_split
            )

        elif model_type == 'svr':
            params = SVRModel.objects.get(parameter=model_parameter)
            return SVR(
                kernel=params.kernel,
                degree=params.degree,
                C=params.C,
                epsilon=params.epsilon
            )

        elif model_type == 'random_forest':
            params = RandomForestModel.objects.get(parameter=model_parameter)
            max_depth = params.max_depth
            return RandomForestRegressor(
                n_estimators=params.n_estimators,
                max_depth=max_depth
            )

        return None

    def save_model_to_db(self, model, name, model_type, model_parameter, accuracy):
        """Serializes and saves the trained model to the database."""
        buf = BytesIO()
        joblib.dump(model, buf)
        buf.seek(0)

        # Create the AIModel instance
        ai_model = AIModel.objects.create(
            name=name,
            model_type=model_type,
            model_data=buf.getvalue(),
            accuracy=accuracy
        )

        # Temporarily disable validation
        model_parameter.validate_on_save = False

        # Link the ModelParameter to the AIModel
        model_parameter.ai_model = ai_model
        model_parameter.save()

        # Re-enable validation
        model_parameter.validate_on_save = True

        print(f"Model {name} saved to database.")
