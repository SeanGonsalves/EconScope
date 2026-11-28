# Limitations and Future Work

[Back to README](../README.md) · [Methodology](METHODOLOGY.md) · [Analysis Findings](ANALYSIS_FINDINGS.md)

## Data coverage

WDI is a panel assembled from national and international sources. Countries differ in reporting frequency, revision practice and institutional capacity. A blank observation is not proof that the corresponding concept is zero.

Poverty, gross savings, labour and secondary-enrolment indicators have substantial missingness. Complete-feature analyses can include a different country sample from descriptive analyses.

## Historical comparability

GDP, population and survey-based indicators are not necessarily harmonized for every revision. National accounts can be rebased or revised after initial release. Exchange-rate measures are sensitive to reporting practices and currency reforms.

The intended 1960–2025 period should not be interpreted as complete annual coverage for every economy and indicator.

## Aggregate treatment

The primary panel excludes codes that do not have region and income metadata. This conservative rule removes many World Bank aggregates, but it does not guarantee that every remaining code is current in all contexts.

Historical income-group labels should not be used as time-varying official classifications. The project uses metadata supplied with the release.

## Missingness and bias

Observations may be missing systematically in lower-income or less frequently measured contexts. Complete-case tests and clustering can overrepresent richer or better-documented economies.

Descriptive means and medians should therefore be accompanied by sample counts and indicator coverage. The notebooks preserve missing values rather than treating them as observed values.

## Statistical interpretation

Pairwise correlations are often calculated across repeated country-years rather than independent countries. Standard p-values can underestimate dependence created by time-series and regional structure.

Kruskal-Wallis tests compare observed distributions but do not adjust for repeated observations or longitudinal dependence. OLS coefficients are associational.

Statistical significance does not establish practical importance or causality.

## Clustering limitations

The clustering sample uses 2010–2019 country means and complete features. The silhouette score is moderate, and four clusters are not externally validated.

PCA is visualization, not a cluster criterion. Cluster numbers are arbitrary labels unless supported by economic and sensitivity checks. The solution is also sensitive to missing-country filtering and indicator selection.

## Forecasting limitations

GDP growth is volatile and affected by shocks not represented in the annual feature set. The test period includes pandemic and recovery effects. A simple linear or tree model is unlikely to capture all structural breaks.

The ML sample includes repeated country observations and no separate country-held-out split. Country-specific fixed effects or autoregressive behavior are not estimated. A strong future implementation should add:

- Rolling-origin validation.
- Country-held-out validation.
- Probabilistic uncertainty intervals.
- Era and shock indicators.
- Model calibration and residual diagnostics.
- A frozen data-release manifest.
- Sensitivity to missingness and imputation.

These additions should be made only when they improve validation and evidence.

## Reproducibility limits

Raw WDI source files are excluded from Git to keep the repository suitable for public release and are therefore not available to every cloned repository. Users must obtain the source release and place it under `data/raw/`.

Package versions are bounded but not locked to a generated environment file. A later machine should be verified against `requirements.txt` and tests.

## Future improvements

Reasonable improvements include complete confidence intervals for key estimates, a data release manifest, confidence in country-held-out validation, consistent image styling and a small set of rolling-origin figures.

Future work should retain analysis-only scope. Dashboards or web applications would not improve the current research objective and are intentionally excluded.
