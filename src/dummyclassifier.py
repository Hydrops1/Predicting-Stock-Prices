from sklearn.dummy import DummyClassifier
from for_models.data_preparation import prepare_data
from for_models.evaluation import evaluate_model

X_train, X_test, y_train, y_test, preprocessor = prepare_data()

model = DummyClassifier(strategy="most_frequent")

model.fit(X_train, y_train)

evaluate_model(model, X_test, y_test, "Dummy Classifier")