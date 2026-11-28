import pandas as pd

from src.model_evaluation import regression_metrics
from src.model_training import build_models, chronological_split


def test_model_pipeline_and_metrics():
    rows = []
    for country in ["A", "B", "C"]:
        for year in range(2000, 2026):
            offset = ord(country) - ord("A")
            rows.append({
                "country_code": country,
                "country_name": country,
                "year": year,
                "target_year": year + 1,
                "region": "Test",
                "income_group": "High income",
                "gdp_growth": float(year - 2000 + offset),
                "inflation": 2.0,
                "unemployment": 5.0,
                "trade_gdp": 40.0,
                "fdi_gdp": 2.0,
                "capital_formation": 20.0,
                "population_growth": 1.0,
            })
    frame = pd.DataFrame(rows)
    frame["target_gdp_growth_next_year"] = frame.groupby("country_code")["gdp_growth"].shift(-1)
    frame["gdp_growth_lag1"] = frame.groupby("country_code")["gdp_growth"].shift(1)
    frame["gdp_growth_lag2"] = frame.groupby("country_code")["gdp_growth"].shift(2)
    for col in ["inflation", "unemployment", "trade_gdp", "fdi_gdp", "capital_formation", "population_growth"]:
        frame[f"{col}_lag1"] = frame.groupby("country_code")[col].shift(1)
    features = ["gdp_growth_lag1", "gdp_growth_lag2", "inflation_lag1",
                "unemployment_lag1", "trade_gdp_lag1", "fdi_gdp_lag1",
                "capital_formation_lag1", "population_growth_lag1"]
    frame = frame.dropna(subset=features + ["target_gdp_growth_next_year"])
    train, validation, test = chronological_split(frame)
    models = build_models(features)
    model = models["linear"]
    model.fit(train[features], train["target_gdp_growth_next_year"])
    predictions = model.predict(test[features])
    metrics = regression_metrics(test["target_gdp_growth_next_year"], predictions)
    assert set(metrics) == {"mae", "rmse", "r2"}
    assert len(train) > 0 and len(validation) > 0 and len(test) > 0
