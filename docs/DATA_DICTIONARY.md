# Data Dictionary

[Back to README](../README.md) · [Data Sources](DATA_SOURCES.md) · [Data Quality Report](../reports/data_quality/dataset_inventory.md)

## Primary panel

The analytical panel has one row per country code and calendar year for eligible individual economies. Metadata columns:

| Column | Type | Meaning |
|---|---|---|
| `country_name` | String | Short WDI country name |
| `country_code` | String | World Bank three-letter economy code |
| `year` | Integer | Calendar year |
| `region` | String | WDI geographic region |
| `income_group` | String | WDI income classification |
| `long_name` | String | Long country/economy name |

## Verified indicators

| Analysis column | WDI code | Concept | Panel missingness |
|---|---|---|---:|
| `gdp_growth` | `NY.GDP.MKTP.KD.ZG` | Annual real GDP growth | 20.346% |
| `gdp_constant` | `NY.GDP.MKTP.KD` | GDP in constant 2015 US dollars | 19.474% |
| `gdp_per_capita` | `NY.GDP.PCAP.KD` | GDP per capita in constant 2015 US dollars | 19.474% |
| `gdp_current` | `NY.GDP.MKTP.CD` | GDP in current US dollars | 17.861% |
| `gdp_per_capita_growth` | `NY.GDP.PCAP.KD.ZG` | Annual GDP per capita growth | 20.346% |
| `inflation` | `FP.CPI.TOTL.ZG` | Consumer price inflation | 36.105% |
| `gdp_deflator_inflation` | `NY.GDP.DEFL.KD.ZG` | GDP deflator inflation | 20.647% |
| `exchange_rate` | `PA.NUS.FCRF` | Official local-currency units per US dollar | 11.933% |
| `unemployment` | `SL.UEM.TOTL.ZS` | Unemployment as share of labour force | 54.399% |
| `labour_force_participation` | `SL.TLF.CACT.ZS` | Labour force participation rate | 53.093% |
| `employment_population_ratio` | `SL.EMP.TOTL.SP.ZS` | Employment-to-population ratio | 54.399% |
| `trade_gdp` | `NE.TRD.GNFS.ZS` | Trade as percentage of GDP | 36.957% |
| `exports_gdp` | `NE.EXP.GNFS.ZS` | Exports as percentage of GDP | 36.957% |
| `imports_gdp` | `NE.IMP.GNFS.ZS` | Imports as percentage of GDP | 36.894% |
| `fdi_gdp` | `BX.KLT.DINV.WD.GD.ZS` | Net FDI inflows as percentage of GDP | 34.178% |
| `capital_formation` | `NE.GDI.TOTL.ZS` | Gross capital formation as percentage of GDP | 39.464% |
| `government_consumption` | `NE.CON.GOVT.ZS` | Government final consumption as percentage of GDP | 39.052% |
| `gross_savings` | `NY.GNS.ICTR.ZS` | Gross savings as percentage of GDP | 54.776% |
| `current_account_balance` | `BN.CAB.XOKA.GD.ZS` | Current account balance as percentage of GDP | 45.727% |
| `population_growth` | `SP.POP.GROW` | Annual population growth | 1.739% |
| `population` | `SP.POP.TOTL` | Total population | 0.209% |
| `life_expectancy` | `SP.DYN.LE00.IN` | Life expectancy at birth | 1.753% |
| `urban_population` | `SP.URB.TOTL.IN.ZS` | Urban population as percentage of total population | 0.000% |
| `poverty_headcount` | `SI.POV.DDAY` | International poverty headcount ratio | 83.005% |
| `secondary_school_enrolment` | `SE.SEC.ENRR` | Gross secondary-school enrolment | 56.151% |

The source table `data/processed/indicator_metadata.csv` contains the corresponding World Bank names, long definitions, units, periodicity and source descriptions.

## Supported missing-value meanings

- `NaN` means no usable WDI observation in the source release.
- Zero is a valid observed value and is not converted to missing.
- Negative values are valid for growth, account balances and deflation observations.
- Missingness differs among indicators and should not be interpreted as zero coverage.

## ML fields

The ML panel adds the following fields:

| Field | Definition |
|---|---|
| `gdp_growth_lag1` | GDP growth in the same country one year earlier |
| `gdp_growth_lag2` | GDP growth in the same country two years earlier |
| `inflation_lag1` | Inflation one year earlier |
| `unemployment_lag1` | Unemployment one year earlier |
| `trade_gdp_lag1` | Trade share one year earlier |
| `fdi_gdp_lag1` | FDI share one year earlier |
| `capital_formation_lag1` | Capital formation share one year earlier |
| `population_growth_lag1` | Population growth one year earlier |
| `target_gdp_growth_next_year` | GDP growth in calendar year t+1 |
| `target_year` | Calendar year of the prediction target |

Missing feature values are not filled in the panel. The model pipeline applies training-only median imputation to ML predictor columns.
