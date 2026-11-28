from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
TABLES_DIR = REPORTS_DIR / "tables"
DATA_QUALITY_DIR = REPORTS_DIR / "data_quality"
MODEL_EVALUATION_DIR = REPORTS_DIR / "model_evaluation"
WDI_CSV = RAW_DIR / "WDICSV.csv"
COUNTRY_CSV = RAW_DIR / "WDICountry.csv"
SERIES_CSV = RAW_DIR / "WDISeries.csv"

RANDOM_SEED = 42

TRAIN_END = 2014
VALIDATION_START = 2015
VALIDATION_END = 2019
TEST_START = 2020

INDICATORS = {
    "gdp_growth": "NY.GDP.MKTP.KD.ZG",
    "gdp_constant": "NY.GDP.MKTP.KD",
    "gdp_per_capita": "NY.GDP.PCAP.KD",
    "gdp_current": "NY.GDP.MKTP.CD",
    "gdp_per_capita_growth": "NY.GDP.PCAP.KD.ZG",
    "inflation": "FP.CPI.TOTL.ZG",
    "gdp_deflator_inflation": "NY.GDP.DEFL.KD.ZG",
    "exchange_rate": "PA.NUS.FCRF",
    "unemployment": "SL.UEM.TOTL.ZS",
    "labour_force_participation": "SL.TLF.CACT.ZS",
    "employment_population_ratio": "SL.EMP.TOTL.SP.ZS",
    "trade_gdp": "NE.TRD.GNFS.ZS",
    "exports_gdp": "NE.EXP.GNFS.ZS",
    "imports_gdp": "NE.IMP.GNFS.ZS",
    "fdi_gdp": "BX.KLT.DINV.WD.GD.ZS",
    "capital_formation": "NE.GDI.TOTL.ZS",
    "government_consumption": "NE.CON.GOVT.ZS",
    "gross_savings": "NY.GNS.ICTR.ZS",
    "current_account_balance": "BN.CAB.XOKA.GD.ZS",
    "population_growth": "SP.POP.GROW",
    "population": "SP.POP.TOTL",
    "life_expectancy": "SP.DYN.LE00.IN",
    "urban_population": "SP.URB.TOTL.IN.ZS",
    "poverty_headcount": "SI.POV.DDAY",
    "secondary_school_enrolment": "SE.SEC.ENRR",
}

