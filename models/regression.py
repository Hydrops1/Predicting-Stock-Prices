import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from for_models.data_preparation import prepare_data
from for_models.evaluation import evaluate_model

X_train, X_test, y_train, y_test, preprocessor = prepare_data(data_path='../data/processed/combined.csv')

# Building the Logistic Regression Pipeline
log_reg_model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(C=.1,max_iter=1000, class_weight="balanced"))
])

# Training and evaluating the model
log_reg_model.fit(X_train, y_train)
'''
print("Train target counts:\n", y_train.value_counts(normalize=True).sort_index())
print("\nTest target counts:\n", y_test.value_counts(normalize=True).sort_index())

probs = log_reg_model.predict_proba(X_test)
print("\nAverage predicted probability per class:")
print(pd.DataFrame(probs, columns=["Sharp dec", "Decline", "Growth", "Sharp gro"]).describe().loc[["mean", "min", "max"]])
'''
predictions, cm = evaluate_model(
    log_reg_model,
    X_test,
    y_test,
    model_name="Logistic Regression"
)
