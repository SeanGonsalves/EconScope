import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def regression_metrics(y_true, y_pred) -> dict:
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    return {
        "mae": mean_absolute_error(y_true, y_pred),
        "rmse": mean_squared_error(y_true, y_pred) ** 0.5,
        "r2": r2_score(y_true, y_pred),
    }


def baseline_predictions(train: pd.DataFrame, evaluation: pd.DataFrame, features: list[str]) -> dict[str, np.ndarray]:
    if "gdp_growth_lag1" not in train:
        raise KeyError("Persistence baseline requires gdp_growth_lag1")
    persistence = evaluation["gdp_growth_lag1"].fillna(train["gdp_growth_lag1"].median()).to_numpy()
    return {
        "historical_mean": np.full(len(evaluation), train["target_gdp_growth_next_year"].mean()),
        "previous_year_persistence": persistence,
    }
