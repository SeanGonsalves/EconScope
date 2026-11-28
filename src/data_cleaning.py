import pandas as pd

from .config import INDICATORS


def wide_to_panel(wdi: pd.DataFrame, country_metadata: pd.DataFrame) -> pd.DataFrame:
    code_to_name = {code: name for name, code in INDICATORS.items()}
    relevant = wdi.loc[wdi["Indicator Code"].isin(code_to_name)].copy()
    country_cols = ["Country Name", "Country Code", "Indicator Code"]
    year_cols = [c for c in relevant.columns if c.isdigit() and 1960 <= int(c) <= 2025]
    relevant = relevant[country_cols + year_cols]
    long = relevant.melt(
        id_vars=country_cols,
        value_vars=year_cols,
        var_name="year",
        value_name="value",
    )
    long["year"] = pd.to_numeric(long["year"], errors="coerce").astype("Int64")
    long["value"] = pd.to_numeric(long["value"], errors="coerce")
    long["indicator"] = long["Indicator Code"].map(code_to_name)
    duplicate_source = long.duplicated(
        ["Country Name", "Country Code", "year", "indicator"], keep=False
    )
    if duplicate_source.any():
        raise ValueError(
            f"Found {int(duplicate_source.sum())} duplicate country-year-indicator source records"
        )
    panel = long.pivot_table(
        index=["Country Name", "Country Code", "year"],
        columns="indicator",
        values="value",
        aggfunc="first",
    ).reset_index()
    panel.columns.name = None
    metadata = country_metadata.rename(
        columns={"Country Name": "Country Name", "Table Name": "country_name"}
    )
    metadata_cols = ["Country Code", "Region", "Income Group", "Long Name"]
    metadata = metadata[metadata_cols].rename(
        columns={"Region": "region", "Income Group": "income_group", "Long Name": "long_name"}
    )
    panel = panel.merge(metadata, on="Country Code", how="left")
    panel = panel.rename(columns={"Country Name": "country_name", "Country Code": "country_code"})

    # WB aggregates have blank Region and Income Group fields in WDICountry.
    panel = panel.loc[panel["region"].notna() & panel["income_group"].notna()].copy()
    panel = panel.sort_values(["country_code", "year"]).reset_index(drop=True)
    return panel


def create_country_metadata(country_metadata: pd.DataFrame) -> pd.DataFrame:
    columns = [
        "Country Code", "Table Name", "Long Name", "Region", "Income Group",
        "Currency Unit", "WB-2 code",
    ]
    available = [c for c in columns if c in country_metadata.columns]
    metadata = country_metadata.loc[country_metadata["Region"].notna() & country_metadata["Income Group"].notna(), available].copy()
    return metadata.rename(columns={
        "Country Code": "country_code",
        "Table Name": "country_name",
        "Long Name": "long_name",
        "Region": "region",
        "Income Group": "income_group",
        "Currency Unit": "currency_unit",
        "WB-2 code": "wb2_code",
    })
