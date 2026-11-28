import pandas as pd


def create_next_year_gdp_growth_target(panel: pd.DataFrame) -> pd.DataFrame:
    frame = panel.sort_values(["country_code", "year"]).copy()
    if frame[["country_code", "year"]].duplicated().any():
        raise ValueError("Country-year rows must be unique before feature engineering")
    next_year = frame[["country_code", "year", "gdp_growth"]].copy()
    next_year["year"] -= 1
    next_year = next_year.rename(
        columns={"gdp_growth": "target_gdp_growth_next_year"}
    )
    frame = frame.merge(next_year, on=["country_code", "year"], how="left")
    return frame


def create_ml_features(panel: pd.DataFrame) -> pd.DataFrame:
    frame = create_next_year_gdp_growth_target(panel)
    lag_specs = {
        "gdp_growth_lag1": ("gdp_growth", 1),
        "gdp_growth_lag2": ("gdp_growth", 2),
        "inflation_lag1": ("inflation", 1),
        "unemployment_lag1": ("unemployment", 1),
        "trade_gdp_lag1": ("trade_gdp", 1),
        "fdi_gdp_lag1": ("fdi_gdp", 1),
        "capital_formation_lag1": ("capital_formation", 1),
        "population_growth_lag1": ("population_growth", 1),
    }
    for lagged_name, (source, lag_years) in lag_specs.items():
        lagged = frame[["country_code", "year", source]].copy()
        lagged["year"] += lag_years
        lagged = lagged.rename(columns={source: lagged_name})
        frame = frame.merge(lagged, on=["country_code", "year"], how="left")
    frame = frame.dropna(subset=["target_gdp_growth_next_year"]).copy()
    frame["target_year"] = frame["year"] + 1
    return frame
