# EconScope

EconScope is an analysis-focused Data Science project built on the World Bank World Development Indicators (WDI) dataset. It converts the supplied bulk WDI release into a reproducible country-year panel, compares economies across regions and income groups, evaluates statistical relationships, identifies descriptive country clusters, and measures whether historical economic indicators predict next-year GDP growth.

This repository does not provide a web application, API or dashboard. Its outputs are analytical notebooks, reusable Python modules, data-quality reports, tables and publication-quality figures.

## Contents

- [Project overview](#project-overview)
- [Research questions](#research-questions)
- [Dataset and indicator selection](#dataset-and-indicator-selection)
- [Repository structure](#repository-structure)
- [Analytical workflow](#analytical-workflow)
- [Key findings](#key-findings)
- [Visualisation gallery](#visualisation-gallery)
- [GDP growth prediction](#gdp-growth-prediction)
- [Installation](#installation)
- [Running the project](#running-the-project)
- [Reproducibility](#reproducibility)
- [Documentation and attribution](#documentation-and-attribution)
- [Limitations and future work](#limitations-and-future-work)

## Project overview

Global economic indicators describe different dimensions of development: output, inflation, labour markets, trade, investment, government activity, population and social outcomes. EconScope examines these measures in a consistent country-year framework while clearly separating individual economies from World Bank regional and income aggregates.

The project has two intended audiences: readers seeking an understandable macroeconomic analysis and developers or evaluators seeking a reproducible implementation. The implementation emphasizes verified indicator codes, explicit missing-data policies, chronological model validation and honest reporting of weak or uncertain results.

## Research questions

1. How have GDP growth and GDP per capita evolved globally and within regions?
2. How do inflation and labour-market indicators vary by country and decade?
3. Are trade, investment and GDP growth associated with economic development?
4. How do outcomes differ among World Bank income groups and geographic regions?
5. Can countries be grouped into descriptive clusters using a fixed recent window?
6. Do prior-year economic indicators improve on simple next-year growth baselines?

Correlation and group-test results are reported as association, not causation.

## Dataset and indicator selection

The primary source is the World Bank WDI bulk dataset. The supplied release contains:

| Source file | Purpose |
|---|---|
| `WDICSV.csv` | Main country-indicator-year table |
| `WDICountry.csv` | Country names, regions and income classifications |
| `WDISeries.csv` | Indicator names, definitions, units and sources |
| `WDIfootnote.csv` | Indicator and country footnotes |
| `WDIcountry-series.csv` | Country-series-specific metadata |
| `WDIseries-time.csv` | Series-time metadata |

The source release contains 398,468 records, 266 country or aggregate codes and 1,498 indicator codes. EconScope verifies and selects 25 proposed indicators. The main processed panel contains 14,322 rows and 217 individual economies from 1960 through 2025.

World Bank aggregate entities are excluded by requiring non-empty Region and Income Group values in `WDICountry.csv`. This is a metadata-based classification rule, not a claim that every classified economy has complete historical observations.

### Indicator categories

| Category | Main indicators |
|---|---|
| Growth and output | Real GDP growth, constant GDP, GDP per capita, current GDP, per-capita growth |
| Inflation and exchange | Consumer inflation, GDP deflator inflation, official exchange rate |
| Labour | Unemployment, labour-force participation, employment-to-population ratio |
| Trade and investment | Trade, exports and imports as GDP shares; FDI net inflows |
| Fiscal and financial accounts | Capital formation, government consumption, gross savings, current account balance |
| Population and development | Population and growth, life expectancy, urbanisation, poverty, secondary enrolment |

The complete code-to-column mapping and source descriptions are in [DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md).

## Repository structure

```text
EconScope/
├── data/
│   ├── raw/                 # Supplied and user-downloaded WDI source files
│   ├── processed/           # Analytical panel, ML panel and metadata reports
│   └── external/            # Reserved for genuinely external supporting files
├── notebooks/               # Nine ordered analysis notebooks
├── src/                     # Reusable data, analysis, statistics and model code
├── reports/
│   ├── figures/             # Final generated visualisations
│   ├── tables/              # Analytical and model tables
│   └── data_quality/        # Data inventory and feasibility documentation
├── docs/                    # Project methodology and findings
├── tests/                   # Data, feature-engineering and pipeline tests
├── main.py                  # End-to-end processed-data pipeline
├── build_and_execute_notebooks.py
├── requirements.txt
└── README.md
```

The repository does not store a trained model archive because no model is promoted as a deployable forecast. Generated reports should be reproducible from the supplied WDI release and source pipeline.

## Analytical workflow

1. **Data understanding:** inspect source dimensions, metadata, country classifications and indicator availability.
2. **Cleaning:** identify 25 indicators, reshape wide WDI records and merge country metadata.
3. **Validation:** check country-year uniqueness, year bounds, missing values and individual-economy eligibility.
4. **Exploratory analysis:** compare distributions, missingness and aggregate coverage.
5. **Growth analysis:** examine global, regional and decade-level growth trends and volatility.
6. **Inflation and employment:** assess labour-market and price trends and pairwise rank associations.
7. **Comparative analysis:** compare selected economies, income groups and trade/investment patterns.
8. **Statistical analysis:** calculate correlations, group tests and adjusted pairwise results.
9. **Clustering:** summarize 2010–2019 country features, standardize, evaluate K-Means and visualize with PCA.
10. **Prediction:** align next-year GDP growth, create country-wise lags and evaluate chronological splits.

Detailed implementation decisions are documented in [METHODOLOGY.md](docs/METHODOLOGY.md).

## Data cleaning and preprocessing

- Valid country and indicator columns are converted to numeric types.
- Zero and negative values are preserved.
- Missing observations remain missing in the processed panel.
- The project does not interpolate or forward-fill historical economic values.
- Country and year records are checked for duplicate keys.
- Regional and income aggregates are excluded from country-level analysis.
- ML observations require an aligned next-year target. Predictor missingness is handled only inside scikit-learn pipelines.
- Median imputation and scaling are fit on training data only.

## Key findings

### Data feasibility and missingness

All 25 proposed indicators are present in the supplied release. Poverty has 83.005% missing values, gross savings 54.776%, unemployment 54.399% and secondary-enrolment 56.151% in the panel. Population and life expectancy are comparatively complete. These differences limit cross-indicator and cross-country conclusions.

### Statistical and economic comparisons

The statistical notebook reports sample sizes and multiple-testing-adjusted pairwise correlations. Regional and income-group group tests are non-parametric or robust where appropriate. Associations are not interpreted as causal effects.

### Clustering

The clustering window is 2010–2019, avoiding the 2020–2025 post-validation period for feature construction. A complete-feature sample of 163 countries is summarized and standardized. A four-cluster K-Means solution produces a silhouette score of 0.2194:

| Cluster | Observed profile |
|---|---|
| 0 | 71 countries; relatively high GDP per capita and established-economy characteristics |
| 1 | 7 countries; high GDP per capita and very open trade profiles |
| 2 | 81 countries; lower GDP per capita, faster mean growth and higher population growth |
| 3 | 4 countries; negative mean growth and high mean inflation |

Cluster labels are descriptive. They are not official World Bank classifications and should not be presented as stable economic types.

## Visualisation gallery

### GDP growth trends

![Global GDP growth trend](reports/figures/04_global_growth_trend.png)

![Regional GDP growth trends](reports/figures/04_regional_growth_trend.png)

### Inflation and labour markets

![Median consumer inflation](reports/figures/05_inflation_trend.png)

![Labour-market indicators](reports/figures/05_labour_trends.png)

### Economic clusters

![Country economic clusters](reports/figures/08_country_clusters.png)

### Prediction diagnostics

![Actual versus predicted growth and residual distribution](reports/figures/09_actual_predicted_residuals.png)

All figures are regenerated by the corresponding notebook or execution workflow.

## GDP growth prediction

The target is `target_gdp_growth_next_year`, aligned from country-specific GDP growth in year t to year t+1.

| Feature | Availability |
|---|---|
| GDP growth lag 1 | Previous year |
| GDP growth lag 2 | Two years earlier |
| Inflation lag 1 | Previous year |
| Unemployment lag 1 | Previous year |
| Trade/GDP lag 1 | Previous year |
| FDI/GDP lag 1 | Previous year |
| Capital formation lag 1 | Previous year |
| Population growth lag 1 | Previous year |

No future observation is used to construct a row. The main panel contains 11,408 ML observations. Chronological split sizes are:

| Partition | Target years | Observations |
|---|---:|---:|
| Training | Through 2014 | 9,137 |
| Validation | 2015–2019 | 1,052 |
| Test | 2020–2025 | 1,219 |

### Baselines and models

- Historical mean
- Previous-year GDP-growth persistence
- Linear Regression
- Ridge Regression
- Random Forest Regressor
- HistGradientBoosting Regressor

Model selection uses validation MAE, not test performance.

| Model | Validation MAE | Validation RMSE | Validation R² |
|---|---:|---:|---:|
| Linear Regression | 2.4791 | 4.5943 | 0.03175 |
| Ridge | 2.4792 | 4.5943 | 0.03176 |
| Random Forest | 2.5406 | 4.6836 | -0.00625 |
| HistGradientBoosting | 2.5962 | 4.7012 | -0.01381 |
| Historical mean | 2.7217 | 4.7513 | -0.03554 |
| Persistence | 3.0464 | 6.0821 | -0.69687 |

Linear regression was selected for test evaluation:

| Test MAE | Test RMSE | Test R² |
|---:|---:|---:|
| 4.3031 | 7.3969 | -0.02865 |

The test period is weaker than validation, especially in 2020. Test MAE for 2020 is 9.5259 compared with 1.9138 in 2025. These results should not be interpreted as reliable forecasting performance.

Detailed diagnostics are in [MODEL_DOCUMENTATION.md](docs/MODEL_DOCUMENTATION.md).

## Installation

### Requirements

- Python 3.11 or 3.12 is recommended.
- The project was verified with Python 3.13 in a Windows environment, but Jupyter kernels may be more stable in a standard Python 3.11/3.12 environment.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Launch VS Code from the project directory:

```powershell
code .
```

Select the same `.venv` interpreter for the notebooks.

## Data download and preparation

1. Obtain the WDI bulk CSV release from the [World Bank Data Catalog](https://datacatalog.worldbank.org/search/dataset/0037712/world-development-indicators).
2. Extract the downloaded files.
3. Copy `WDICSV.csv`, `WDICountry.csv`, `WDISeries.csv`, `WDIfootnote.csv`, `WDIcountry-series.csv` and `WDIseries-time.csv` into `data/raw/`.
4. Do not overwrite or edit the supplied raw files.

Raw CSV files are intentionally ignored by Git. Reproduction therefore requires obtaining the WDI source files or retaining the raw dataset outside version control.

## Running the project

Build the processed and supporting datasets:

```powershell
python main.py
```

Run the automated tests:

```powershell
python -m pytest -q
```

Run Ruff:

```powershell
ruff check src main.py tests build_and_execute_notebooks.py
```

Execute every notebook from the repository root:

```powershell
python build_and_execute_notebooks.py
```

The notebooks can also be opened individually and run from top to bottom in Jupyter. Start Jupyter with:

```powershell
python -m jupyter notebook
```

Open the notebook files in numerical order because they describe an intended research sequence.

## Reproducibility

- `src/config.py` centralizes source paths and indicator codes.
- `main.py` builds the analytical panel before notebooks use it.
- No historical values are invented or fill-forwarded.
- Country lags are joined by exact country and calendar year.
- Test rows are not used for model selection.
- Random seeds are set for forests and clustering.
- Processed outputs can be regenerated from WDI raw files.
- Source file hashes should be compared before reproducing a historical release.

## Documentation and attribution

| Document | Purpose |
|---|---|
| [Project Overview](docs/PROJECT_OVERVIEW.md) | Research motivation, scope and design |
| [Data Dictionary](docs/DATA_DICTIONARY.md) | Indicator codes, names and units |
| [Data Sources](docs/DATA_SOURCES.md) | Source release, metadata and attribution |
| [Methodology](docs/METHODOLOGY.md) | Cleaning, statistics, clustering and modelling |
| [Analysis Findings](docs/ANALYSIS_FINDINGS.md) | Evidence-supported analytical findings |
| [Model Documentation](docs/MODEL_DOCUMENTATION.md) | Target, features, validation and metrics |
| [Limitations](docs/LIMITATIONS.md) | Data and interpretive constraints |

Primary source: World Bank, *World Development Indicators*. Official documentation is available in the [World Bank Data Catalog](https://datacatalog.worldbank.org/search/dataset/0037712/world-development-indicators) and [WDI data topics](https://datatopics.worldbank.org/world-development-indicators/). The repository code uses the MIT licence; WDI use remains subject to the World Bank source terms.

## Limitations and future work

Missingness, revised national accounts, heterogeneous reporting frequency and post-pandemic structural breaks reduce cross-country and predictive comparability. Clusters are descriptive and not externally validated. GDP growth remains volatile and difficult to predict from a small annual feature set.

Future work could add rolling-origin validation, country-held-out evaluation, uncertainty intervals, more transparent missingness coverage by model split, and a rolling source-release manifest. It should not add these features until they improve measured reliability.
