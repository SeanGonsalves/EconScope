# Analysis Findings

[Back to README](../README.md) · [Methodology](METHODOLOGY.md) · [Model Documentation](MODEL_DOCUMENTATION.md)

## Dataset feasibility

The supplied WDI source is usable for the intended analysis:

- 398,468 source records
- 266 source country or aggregate codes
- 1,498 source indicator codes
- 25 verified proposed indicator codes
- 217 individual economies in the country panel
- 14,322 economy-year rows
- 1960–2025 historical window

These dimensions describe the metadata-based panel. They do not mean every indicator is complete for every economy and year.

## Missingness

Missing observations vary substantially:

| Indicator | Panel missingness |
|---|---:|
| Poverty headcount | 83.005% |
| Secondary school enrolment | 56.151% |
| Gross savings | 54.776% |
| Unemployment | 54.399% |
| Employment-to-population ratio | 54.399% |
| Labour-force participation | 53.093% |
| Current account balance | 45.727% |
| Capital formation | 39.464% |
| Government consumption | 39.052% |

Population is 0.209% missing and life expectancy is 1.753% missing in the primary panel. Missingness explains much of the difference between a broad economic panel and the smaller complete-feature clustering and modelling samples.

## Growth and development

The panel supports global, regional and decade-level growth comparisons. The decade summaries show a lower 2020s mean in the observed partial decade, but this decade is incomplete at the source horizon and includes the 2020 pandemic shock. It should not be compared as a complete decade.

GDP growth and GDP per capita should be interpreted in the same country-year sample only when the source indicator is observed. The project also distinguishes real growth from GDP per-capita levels rather than treating them as interchangeable measures.

## Inflation and labour markets

The exploratory and inflation notebooks provide median inflation and labour-market trends over time, country distributions and Spearman rank associations. The repeated panel structure is not treated as independent in descriptive correlation estimates.

Observed Spearman correlations include:

- GDP growth and inflation: 0.093
- GDP growth and unemployment: -0.139
- GDP per capita and inflation: -0.372

These coefficients describe association in matched country-year observations and do not establish causal effects.

## Comparative analysis

Income-group summaries show lower median GDP per capita in lower-income groups and different trade and FDI profiles. Comparisons remain conditional on observations of every indicator involved. No equal coverage is assumed across groups.

## Statistical findings

The Kruskal-Wallis GDP-per-capita comparison across four income groups has n=11,533 and statistic 9,057.08. The regional growth comparison has statistic 156.49 and p-value approximately 3.27×10^-31. These results indicate substantial between-group differences in the observed samples but do not quantify the full sampling bias created by missingness.

The statistical module applies Benjamini-Hochberg correction to pairwise Pearson p-values. It is important to distinguish a small p-value from a practically large effect.

## Clustering

The clustering sample contains 163 countries. The country means cover 2010–2019 and produce complete-feature observations for:

- GDP growth
- GDP per capita
- Inflation
- Unemployment
- Trade share
- FDI share
- Capital formation
- Population growth
- Life expectancy

A four-cluster K-Means solution has a silhouette score of 0.2194:

| Cluster | Countries | Representative profile |
|---|---:|---|
| 0 | 71 | Higher GDP per capita and 76.79-year mean life expectancy |
| 1 | 7 | GDP per capita 44,487.68 and trade share 274.73 |
| 2 | 81 | Lower GDP per capita, 4.61% mean growth and 66.93-year life expectancy |
| 3 | 4 | Negative mean growth and 60.99% mean inflation |

The cluster profiles are sensitive to missing-feature filtering and should not be represented as economic policy categories.

## Forecasting findings

The ML panel contains 11,408 observations. The chronological split contains 9,137 training, 1,052 validation and 1,219 test observations.

| Model | Validation MAE | Validation RMSE | Validation R² |
|---|---:|---:|---:|
| Linear Regression | 2.4791 | 4.5943 | 0.03175 |
| Ridge | 2.4792 | 4.5943 | 0.03176 |
| Random Forest | 2.5406 | 4.6836 | -0.00625 |
| HistGradientBoosting | 2.5962 | 4.7012 | -0.01381 |
| Historical mean | 2.7217 | 4.7513 | -0.03554 |
| Persistence | 3.0464 | 6.0821 | -0.69687 |

Linear regression had the lowest validation MAE and was selected before test evaluation. Test performance was:

- MAE: 4.3031
- RMSE: 7.3969
- R²: -0.02865

Test error was highest in 2020 (MAE 9.5259), followed by 2021–2022. Low-income test observations had lower MAE (2.9268) than high-income observations (4.9660), but the latter group has more observations and a different target distribution.

The model is a benchmark rather than a reliable forecast system. Structural breaks and the limited historical feature set make performance sensitive to period and country.
