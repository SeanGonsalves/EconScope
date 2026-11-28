from collections.abc import Iterable

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from .config import TEST_START, TRAIN_END, VALIDATION_END, VALIDATION_START


def chronological_split(frame: pd.DataFrame, target_year: str = "target_year"):
    train = frame.loc[frame[target_year] <= TRAIN_END].copy()
    validation = frame.loc[
        (frame[target_year] >= VALIDATION_START)
        & (frame[target_year] <= VALIDATION_END)
    ].copy()
    test = frame.loc[frame[target_year] >= TEST_START].copy()
    return train, validation, test


def make_preprocessing_pipeline(features: Iterable[str]):
    features = list(features)
    numeric = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    return ColumnTransformer([("numeric", numeric, features)], remainder="drop")


def build_models(features: list[str], seed: int = 42) -> dict:
    prep = make_preprocessing_pipeline(features)
    prep_linear = make_preprocessing_pipeline(features)
    return {
        "linear": Pipeline([("preprocess", prep_linear), ("model", LinearRegression())]),
        "ridge": Pipeline([("preprocess", prep), ("model", Ridge(alpha=10.0))]),
        "random_forest": Pipeline([("preprocess", prep_linear), (
            "model", RandomForestRegressor(n_estimators=300, min_samples_leaf=5, random_state=seed, n_jobs=-1)
        )]),
        "hist_gradient_boosting": Pipeline([("preprocess", prep_linear), (
            "model", HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, random_state=seed)
        )]),
    }
