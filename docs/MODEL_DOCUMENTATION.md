# GDP Growth Prediction Model

[Back to README](../README.md) · [Methodology](METHODOLOGY.md) · [Analysis Findings](ANALYSIS_FINDINGS.md)

## Problem

EconScope estimates next-year real GDP growth using economic indicators observed through a country-year row. The supervised target is:

```text
target_gdp_growth_next_year = GDP growth in country c, year t + 1
```

The task is a regression problem. It does not estimate causal GDP effects or provide a deployable macroeconomic forecast.

## Data alignment

The feature table is built within each country. The implementation requires exact country-code and calendar-year joins:

| Field | Source year |
|---|---|
| GDP growth lag 1 | t-1 |
| GDP growth lag 2 | t-2 |
| Inflation lag 1 | t-1 |
| Unemployment lag 1 | t-1 |
| Trade/GDP lag 1 | t-1 |
| FDI/GDP lag 1 | t-1 |
| Capital formation lag 1 | t-1 |
| Population growth lag 1 | t-1 |
| Target | t+1 |

No target year is used to construct its own predictors. A missing calendar year does not result in an adjacent-year substitute.

The ML panel contains 11,408 rows. Target years run from 1961 to 2025.

## Missing predictors

ML predictor missingness is retained until model fitting. Numeric preprocessing uses median imputation and, for linear/ridge models, standardization. The imputer and scaler are fitted only inside the training portion of a pipeline.

The target must be present. A target may be removed if GDP growth is missing in t+1.

## Chronological partitions

| Partition | Target years | Rows |
|---|---|---:|
| Training | 1961–2014 | 9,137 |
| Validation | 2015–2019 | 1,052 |
| Test | 2020–2025 | 1,219 |

The complete panel is not randomly shuffled. The test set is held out until model selection is complete.

## Baselines

### Historical mean

The historical mean baseline predicts the mean training target for every validation or test row.

### Previous-year persistence

The persistence baseline predicts the current year's GDP growth as next year's growth. It uses `gdp_growth_lag1` and is a more realistic persistence benchmark for the target.

## Candidate models

| Model | Preprocessing | Model setting |
|---|---|---|
| Linear Regression | Median imputation and standardization | Ordinary least squares |
| Ridge | Median imputation and standardization | Ridge alpha 10.0 |
| Random Forest | Median imputation | 300 trees, minimum leaf 5 |
| HistGradientBoosting | Median imputation | 200 iterations, learning rate 0.05 |

Random seeds are fixed. The random forest and boosting models use no test-derived tuning.

## Validation metrics

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear Regression | 2.4791 | 4.59434 | 0.03175 |
| Ridge | 2.4792 | 4.59432 | 0.03176 |
| Random Forest | 2.5406 | 4.68363 | -0.00625 |
| HistGradientBoosting | 2.5962 | 4.70119 | -0.01381 |
| Historical mean | 2.7217 | 4.75131 | -0.03554 |
| Previous-year persistence | 3.0464 | 6.08210 | -0.69687 |

Linear regression has the lowest validation MAE and was selected for test evaluation. Ridge is marginally better in RMSE and R², but model selection should be defined before test evaluation. EconScope selected by MAE because the primary metric is MAE.

## Test evaluation

After model selection, linear regression is fitted on training and validation data and evaluated on target years 2020–2025.

| Metric | Result |
|---|---:|
| MAE | 4.3031 |
| RMSE | 7.3969 |
| R² | -0.02865 |

The test result is worse than validation and worse than a stable training mean on R². The model should not be presented as reliable for future forecasting.

## Group diagnostics

Test MAE differs by target year:

| Year | Observations | MAE |
|---:|---:|---:|
| 2020 | 210 | 9.5259 |
| 2021 | 210 | 4.2190 |
| 2022 | 209 | 4.3636 |
| 2023 | 204 | 2.9191 |
| 2024 | 200 | 2.4783 |
| 2025 | 186 | 1.9138 |

Test MAE is 4.9660 for high-income observations, 2.9268 for low-income observations, 3.5282 for lower-middle-income observations and 4.5263 for upper-middle-income observations.

Group metrics describe model residual behavior and are not evidence that income group causes prediction error.

## Residual interpretation

The residual plot is generated in `09_gdp_growth_prediction.ipynb`. 2020 has a large negative actual-growth period and substantially larger test error. Residuals should be checked for:

- Heteroskedasticity.
- Pandemic or country-specific shocks.
- Residual dependence across years.
- Missing-feature imbalance.
- Outlier influence.

## Recommended next validation

A stronger later implementation could add expanding-origin rolling validation and country-held-out splits. It should not be substituted for the current chronological test without defining which split is used for model selection.
