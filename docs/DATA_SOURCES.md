# Data Sources

[Back to README](../README.md) · [Data Dictionary](DATA_DICTIONARY.md) · [Methodology](METHODOLOGY.md)

## Primary source

The primary source is the World Bank **World Development Indicators** database:

- [World Bank WDI Data Catalog](https://datacatalog.worldbank.org/search/dataset/0037712/world-development-indicators)
- [WDI Data Topics](https://datatopics.worldbank.org/world-development-indicators/)
- [World Bank DataBank](https://databank.worldbank.org/source/world-development-indicators)

WDI combines indicators sourced by the World Bank and international or national statistical agencies. Definitions and revision status must therefore be interpreted at indicator level.

## Supplied release

The supplied workspace contained the following files:

| File | Role |
|---|---|
| `WDICSV.csv` | Country-indicator-year observations |
| `WDICountry.csv` | Country names and geographic/income metadata |
| `WDISeries.csv` | Indicator definitions, units and source text |
| `WDIfootnote.csv` | Footnote annotations |
| `WDIcountry-series.csv` | Country-series metadata |
| `WDIseries-time.csv` | Time-specific series metadata |

The main table contains 398,468 rows and 1,498 indicator codes. The country table contains 266 source codes. The indicator metadata table covers 1,498 Series Codes.

## Source acquisition

Users should:

1. Download or copy the WDI bulk release from the official catalog.
2. Preserve the extracted files under `data/raw/`.
3. Keep original names and source values unchanged.
4. Run `python main.py` to regenerate processed tables.

If a downloaded release differs in country count, indicator metadata or release years, the repository should be rerun and documentation updated from actual outputs.

## Indicator verification

All 25 proposed indicator codes are present in the supplied release. Verification is recorded in `data/processed/indicator_verification.csv`. The source metadata is also filtered and rewritten to `data/processed/indicator_metadata.csv`.

## Country metadata

`WDICountry.csv` provides the region and income group used for the eligibility policy. Blank Region and Income Group fields identify many aggregate entities. The primary panel contains 217 economies after that filter.

## Known source concerns

- Indicator coverage begins and ends differently.
- National account and survey revisions can affect historical comparability.
- Missing values do not always mean that a concept is structurally zero.
- Official exchange rates are not equivalent to purchasing-power measures.
- Income classifications reflect metadata as supplied rather than a separate historical treatment.
- Poverty and labour indicators have substantial missingness.

## Attribution

Use the World Bank attribution and terms associated with the WDI release. EconScope's Python and documentation are licensed separately under the repository MIT License. WDI source data remains subject to the World Bank's source terms and should not be interpreted as newly created by this repository.
