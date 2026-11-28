import pandas as pd


def decade(series_year: pd.Series) -> pd.Series:
    return (series_year // 10 * 10).astype(int).astype(str) + "s"


def regional_annual_means(panel: pd.DataFrame, indicator: str) -> pd.DataFrame:
    if indicator not in panel:
        raise KeyError(f"Indicator not found: {indicator}")
    return (panel.dropna(subset=[indicator])
            .groupby(["region", "year"], as_index=False)[indicator]
            .agg(["count", "mean", "median"]).reset_index())


def rolling_summary(panel: pd.DataFrame, indicator: str, window: int = 5) -> pd.DataFrame:
    frame = panel.sort_values(["country_code", "year"]).copy()
    frame[f"{indicator}_rolling_{window}y"] = (
        frame.groupby("country_code")[indicator].transform(
            lambda values: values.rolling(window, min_periods=window // 2).mean()
        )
    )
    return frame


def growth_volatility(panel: pd.DataFrame) -> pd.DataFrame:
    return (panel.dropna(subset=["gdp_growth"])
            .groupby("country_code", as_index=False)
            .agg(country_name=("country_name", "first"),
                 region=("region", "first"),
                 income_group=("income_group", "first"),
                 growth_mean=("gdp_growth", "mean"),
                 growth_std=("gdp_growth", "std"),
                 observations=("gdp_growth", "count")))
