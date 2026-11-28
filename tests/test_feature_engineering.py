import pandas as pd

from src.feature_engineering import create_ml_features


def test_lags_are_country_wise_and_target_is_aligned():
    panel = pd.DataFrame({
        "country_code": ["A", "A", "A", "A", "B", "B", "B", "B"],
        "year": [2010, 2011, 2012, 2013, 2010, 2011, 2012, 2013],
        "gdp_growth": [1.0, 2.0, 3.0, 4.0, 10.0, 20.0, 30.0, 40.0],
        "inflation": [1.1, 1.2, 1.3, 1.4, 2.1, 2.2, 2.3, 2.4],
        "unemployment": [4.0, 5.0, 6.0, 7.0, 7.0, 8.0, 9.0, 10.0],
        "trade_gdp": [20.0, 21.0, 22.0, 23.0, 30.0, 31.0, 32.0, 33.0],
        "fdi_gdp": [1.0, 1.1, 1.2, 1.3, 2.0, 2.1, 2.2, 2.3],
        "capital_formation": [10.0, 11.0, 12.0, 13.0, 20.0, 21.0, 22.0, 23.0],
        "population_growth": [0.5, 0.6, 0.7, 0.8, 1.5, 1.6, 1.7, 1.8],
    })
    ml = create_ml_features(panel)
    row = ml.loc[(ml["country_code"] == "A") & (ml["target_year"] == 2013)].iloc[0]
    assert row["gdp_growth_lag1"] == 2.0
    assert row["gdp_growth_lag2"] == 1.0
    assert row["target_gdp_growth_next_year"] == 4.0


def test_missing_calendar_year_does_not_create_cross_year_alignment():
    panel = pd.DataFrame({
        "country_code": ["A", "A"],
        "year": [2010, 2012],
        "gdp_growth": [1.0, 3.0],
        "inflation": [1.1, 1.3],
        "unemployment": [4.0, 6.0],
        "trade_gdp": [20.0, 22.0],
        "fdi_gdp": [1.0, 1.2],
        "capital_formation": [10.0, 12.0],
        "population_growth": [0.5, 0.7],
    })
    ml = create_ml_features(panel)
    assert ml.empty
