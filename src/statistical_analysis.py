from collections.abc import Iterable

import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests


def pearson_spearman(frame: pd.DataFrame, columns: Iterable[str]) -> pd.DataFrame:
    columns = list(columns)
    records = []
    for i, left in enumerate(columns):
        for right in columns[i + 1:]:
            pair = frame[[left, right]].dropna()
            if len(pair) >= 3:
                pearson = stats.pearsonr(pair[left], pair[right])
                spearman = stats.spearmanr(pair[left], pair[right])
                records.append({
                    "left": left, "right": right, "n": len(pair),
                    "pearson_r": pearson.statistic,
                    "pearson_p": pearson.pvalue,
                    "spearman_rho": spearman.statistic,
                    "spearman_p": spearman.pvalue,
                })
    return pd.DataFrame(records)


def kruskal_across_groups(frame: pd.DataFrame, value: str, group: str) -> dict:
    groups = [values[value].dropna().to_numpy() for _, values in frame.groupby(group)]
    if len(groups) < 2 or any(len(values) < 2 for values in groups):
        raise ValueError("At least two groups with sufficient observations are required")
    statistic, p_value = stats.kruskal(*groups)
    return {"statistic": float(statistic), "p_value": float(p_value), "groups": len(groups)}


def benjamini_hochberg(frame: pd.DataFrame, p_column: str = "pearson_p") -> pd.DataFrame:
    if frame.empty:
        return frame
    result = frame.copy()
    result["p_adjusted"] = multipletests(result[p_column].fillna(1).to_numpy(), method="fdr_bh")[1]
    return result
