# Initial Dataset Inventory and Feasibility

- Main WDI table: `data/raw/WDICSV.csv`, 398,468 rows and 1,498 indicator codes.
- Country metadata: `data/raw/WDICountry.csv`, 265 rows.
- Indicator metadata: `data/raw/WDISeries.csv`, 1,498 Series Code records.
- Footnotes and supplementary metadata: footnote, country-series and series-time CSV files.
- Proposed indicator verification: 25 of 25 codes found.
- Individual economy eligibility: Region and Income Group must both be populated.
- Primary panel: 217 economies, 14,322 country-year rows, 1960–2025.
- Aggregate exclusion count: 49 World Bank or metadata aggregate codes; 266 source codes minus 217 classified economies.
- ML feasibility: 11,408 observations with year-aligned target and lag fields, target years 1961–2025. Missing predictor values are retained for training-only imputation.
- Temporal split feasibility: 9,137 training, 1,052 validation and 1,219 test target-year observations.

The supplied dataset is usable. Missingness is uneven and poverty coverage is very sparse, so optional poverty and secondary enrolment indicators do not control the core panel.
