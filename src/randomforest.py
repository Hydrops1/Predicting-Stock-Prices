
import numpy as np
from sklearn.pipeline import Pipeline
from for_models.data_preparation import prepare_data
from sklearn.ensemble import RandomForestClassifier
from for_models.evaluation import evaluate_model

X_train, X_test, y_train, y_test, preprocessor = prepare_data()


clf = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier())
    ]
)

clf.fit(X_train, y_train)

evaluate_model(clf, X_test, y_test)

