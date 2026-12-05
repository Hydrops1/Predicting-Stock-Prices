
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def prepare_data(data_path="../data/processed/combined.csv", test_size=0.2, random_state=42):
    df = pd.read_csv(data_path)
    excluded_columns = [
        "Date",
        "Brand_Name",
        "Ticker",
        "Target"
    ]

    X = df.drop(columns=excluded_columns)
    y = df["Target"].astype(int)

    categorical_features = [
        "Industry_Tag",
        "Country"
    ]

    categorical_features = [
        col for col in categorical_features if col in X.columns
    ]

    numeric_features = [
        col for col in X.columns
        if col not in categorical_features
    ]

    X = X[numeric_features + categorical_features]

    # Train / Test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y
    )

    # preprocessing
    numeric_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])
    categorical_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(
            strategy="constant",
            fill_value="Unknown"
        )),
        ("onehot", OneHotEncoder(handle_unknown="ignore"))
    ])
    preprocessor = ColumnTransformer(transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ])

    print("Data preparation completed!")
    print("Dataset:", X.shape)
    print("Train:", X_train.shape)
    print("Test:", X_test.shape)
    print("\nTarget distribution:")
    print(y.value_counts(normalize=True).sort_index())

    return X_train, X_test, y_train, y_test, preprocessor
