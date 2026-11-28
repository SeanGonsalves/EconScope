"""Build EconScope processed datasets and base reports."""

import json
import logging

import pandas as pd

from src.config import (
    COUNTRY_CSV,
    FIGURES_DIR,
    INDICATORS,
    MODEL_EVALUATION_DIR,
    PROCESSED_DIR,
    SERIES_CSV,
    WDI_CSV,
)
from src.data_cleaning import create_country_metadata, wide_to_panel
from src.data_loader import read_country_metadata, read_indicator_metadata, read_wdi
from src.data_validation import (
    country_coverage_summary,
    missingness_summary,
    validate_panel,
)
from src.feature_engineering import create_ml_features

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
LOGGER = logging.getLogger(__name__)


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    MODEL_EVALUATION_DIR.mkdir(parents=True, exist_ok=True)

    wdi = read_wdi(WDI_CSV)
    country_metadata = read_country_metadata(COUNTRY_CSV)
    series_metadata = read_indicator_metadata(SERIES_CSV)

    panel = wide_to_panel(wdi, country_metadata)
    panel.to_parquet(PROCESSED_DIR / "economic_panel.parquet", index=False)

    ml_panel = create_ml_features(panel)
    ml_panel.to_parquet(PROCESSED_DIR / "economic_panel_ml.parquet", index=False)

    country_metadata_out = create_country_metadata(country_metadata)
    country_metadata_out.to_csv(PROCESSED_DIR / "country_metadata.csv", index=False)

    indicator_metadata = series_metadata.loc[
        series_metadata["Series Code"].isin(INDICATORS.values()),
        ["Series Code", "Topic", "Indicator Name", "Short definition", "Long definition", "Unit of measure", "Periodicity", "Source"]
    ].copy()
    indicator_metadata["column_name"] = indicator_metadata["Series Code"].map(
        {code: name for name, code in INDICATORS.items()}
    )
    indicator_metadata.to_csv(PROCESSED_DIR / "indicator_metadata.csv", index=False)

    missingness_summary(panel).to_csv(PROCESSED_DIR / "data_quality_summary.csv", index=False)
    country_coverage_summary(panel).to_csv(PROCESSED_DIR / "country_coverage_summary.csv", index=False)

    verification = pd.DataFrame([
        {"column_name": name, "indicator_code": code,
         "found": bool((wdi["Indicator Code"] == code).any()),
         "source_rows": int((wdi["Indicator Code"] == code).sum())}
        for name, code in INDICATORS.items()
    ])
    verification.to_csv(PROCESSED_DIR / "indicator_verification.csv", index=False)

    validation = validate_panel(panel)
    validation.update({
        "source_rows": len(wdi),
        "source_countries_or_entities": wdi["Country Code"].nunique(),
        "source_indicators": wdi["Indicator Code"].nunique(),
        "verified_indicators": int(verification["found"].sum()),
        "ml_rows": len(ml_panel),
        "ml_target_year_min": int(ml_panel["target_year"].min()) if not ml_panel.empty else None,
        "ml_target_year_max": int(ml_panel["target_year"].max()) if not ml_panel.empty else None,
    })
    with open(PROCESSED_DIR / "pipeline_summary.json", "w", encoding="utf-8") as handle:
        json.dump(validation, handle, indent=2)

    LOGGER.info("Created economic panel: %s rows, %s countries", len(panel), panel["country_code"].nunique())
    LOGGER.info("Created ML panel: %s rows", len(ml_panel))
    LOGGER.info("Verified indicators: %s", int(verification["found"].sum()))


if __name__ == "__main__":
    main()
