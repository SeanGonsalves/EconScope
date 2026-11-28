# Project Overview

[Back to README](../README.md) · [Methodology](METHODOLOGY.md) · [Analysis Findings](ANALYSIS_FINDINGS.md)

## Motivation

Economic indicators are recorded at different frequencies, for different countries and over different historical periods. A reliable project must first distinguish source coverage from analytical coverage, and it must keep aggregate entities separate from individual economies. EconScope is designed around those constraints.

The project uses the World Bank World Development Indicators (WDI) bulk release to study output, inflation, labour markets, trade, investment, population and social development. It also demonstrates the limits of a simple historical GDP-growth forecast.

## Scope

- Historical window: 1960–2025.
- Geographic unit: individual economies with both region and income-group metadata.
- Primary panel: 14,322 country-year rows and 217 economies.
- Verified indicators: 25.
- ML target: next-year GDP growth.
- Analysis mode: notebooks and reusable Python functions, not a web application.

The 1960–2025 window describes the intended source scope. It does not imply that every indicator is observed for every country or year.

## Objectives

1. Convert the wide WDI extract into a validated country-year panel.
2. Assess missingness and historical coverage without inventing observations.
3. Describe growth and development patterns across regions and income groups.
4. Examine inflation and labour-market patterns.
5. Compare trade, investment and GDP outcomes.
6. Quantify pairwise associations and group differences.
7. Develop descriptive country clusters for a recent defensible window.
8. Build a chronological supervised-learning benchmark for next-year growth.

## Research questions

| Area | Question |
|---|---|
| Growth | How have global, regional and country GDP growth patterns changed across decades? |
| Development | How does GDP per capita differ across regions and income groups? |
| Inflation and labour | How are inflation and labour-market indicators distributed and related to growth? |
| Trade and investment | Are trade openness and FDI associated with GDP development outcomes? |
| Clustering | Do countries form interpretable 2010–2019 economic profiles? |
| Forecasting | Do annual lags improve over historical-mean or persistence baselines? |

## Analytical design

The project is implemented in numerical order:

1. Data understanding
2. Cleaning
3. Exploratory analysis
4. Growth analysis
5. Inflation and employment
6. Comparative analysis
7. Statistical analysis
8. Clustering
9. GDP-growth prediction

Reusable logic is kept in `src/`. The notebooks demonstrate analytical decisions and visualize outputs; they should not duplicate the full processing pipeline.

## Eligibility policy

A WDI code is included in the primary country panel only when `Region` and `Income Group` are populated in `WDICountry.csv`. This excludes World Bank regional aggregates, income aggregates and other entities that do not represent a single economy. The policy is based on metadata and should be rechecked if the country metadata release changes.

## Interpretation principles

- Missing values are not converted to zeros.
- Negative and zero values remain valid observations.
- Correlation is descriptive and does not establish causality.
- Statistical significance is considered alongside sample size and practical scale.
- Cluster labels require economic interpretation and are not official classifications.
- Prediction is benchmarked honestly; weak test performance is not hidden.

## Expected users

The repository can support a research portfolio, an undergraduate data science submission or a reproducible macroeconomic analysis workflow. It requires no web framework or server-side deployment.
