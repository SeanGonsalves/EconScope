import pandas as pd


def validate_panel(panel: pd.DataFrame) -> dict:
    duplicate_count = int(panel.duplicated(["country_code", "year"]).sum())
    invalid_years = int((panel["year"].isna() | (panel["year"] < 1960) | (panel["year"] > 2025)).sum())
    missing_country = int(panel["country_code"].isna().sum())
    if duplicate_count:
        raise ValueError(f"Found {duplicate_count} duplicate country-year rows")
    if invalid_years:
        raise ValueError(f"Found {invalid_years} invalid observation years")
    if missing_country:
        raise ValueError(f"Found {missing_country} rows without country codes")
    return {
        "rows": len(panel),
        "countries": panel["country_code"].nunique(),
        "year_min": int(panel["year"].min()),
        "year_max": int(panel["year"].max()),
        "duplicates": duplicate_count,
        "invalid_years": invalid_years,
    }


def missingness_summary(panel: pd.DataFrame) -> pd.DataFrame:
    counts = panel.isna().sum()
    return pd.DataFrame({
        "column": counts.index,
        "missing_count": counts.values,
        "missing_percent": (counts.values / len(panel) * 100).round(3),
    })


def country_coverage_summary(panel: pd.DataFrame) -> pd.DataFrame:
    indicator_cols = [c for c in panel.columns if c not in {
        "country_name", "country_code", "year", "region", "income_group", "long_name"
    }]
    records = []
    for country, group in panel.groupby(["country_code", "country_name"], sort=True):
        records.append({
            "country_code": country[0],
            "country_name": country[1],
            "observed_years": int(group["year"].nunique()),
            "first_year": int(group["year"].min()),
            "last_year": int(group["year"].max()),
            "core_gdp_growth_observations": int(group["gdp_growth"].notna().sum()) if "gdp_growth" in group else 0,
            "indicator_average_coverage_percent": round(group[indicator_cols].notna().mean().mean() * 100, 2),
        })
    return pd.DataFrame(records)
