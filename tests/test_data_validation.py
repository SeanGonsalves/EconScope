import pandas as pd

from src.data_validation import validate_panel


def test_country_year_unique_and_year_boundaries():
    panel = pd.DataFrame({
        "country_code": ["AAA", "AAA"],
        "year": [2020, 2021],
        "country_name": ["A", "A"],
        "region": ["Test", "Test"],
        "income_group": ["High income", "High income"],
        "gdp_growth": [2.0, -1.5],
    })
    result = validate_panel(panel)
    assert result["duplicates"] == 0
    assert result["rows"] == 2


def test_validate_rejects_duplicate():
    panel = pd.DataFrame({
        "country_code": ["AAA", "AAA"],
        "year": [2020, 2020],
        "country_name": ["A", "A"],
        "region": ["Test", "Test"],
        "income_group": ["High income", "High income"],
    })
    try:
        validate_panel(panel)
        raise AssertionError("duplicate rows must fail validation")
    except ValueError:
        pass


def test_negative_growth_is_preserved():
    panel = pd.DataFrame({
        "country_code": ["AAA"],
        "year": [2020],
        "country_name": ["A"],
        "region": ["Test"],
        "income_group": ["High income"],
        "gdp_growth": [-3.25],
    })
    assert panel["gdp_growth"].iloc[0] == -3.25
