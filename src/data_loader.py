from collections.abc import Iterable
from pathlib import Path

import pandas as pd


def read_wdi(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"WDI source not found: {path}")
    return pd.read_csv(path, encoding="utf-8-sig", low_memory=False)


def read_country_metadata(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Country metadata not found: {path}")
    return pd.read_csv(path, encoding="utf-8-sig")


def read_indicator_metadata(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Indicator metadata not found: {path}")
    return pd.read_csv(path, encoding="utf-8-sig")


def verify_indicator_codes(wdi: pd.DataFrame, indicator_codes: Iterable[str]) -> pd.DataFrame:
    requested = set(indicator_codes)
    found = wdi.loc[wdi["Indicator Code"].isin(requested), ["Indicator Code", "Indicator Name"]].drop_duplicates()
    found = found.set_index("Indicator Code").reindex(sorted(requested)).reset_index()
    found["verified"] = found["Indicator Name"].notna()
    return found
