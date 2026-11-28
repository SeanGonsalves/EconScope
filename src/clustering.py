import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


def prepare_country_features(panel: pd.DataFrame, end_year: int = 2019) -> tuple[pd.DataFrame, list[str]]:
    feature_cols = [
        "gdp_growth", "gdp_per_capita", "inflation", "unemployment",
        "trade_gdp", "fdi_gdp", "capital_formation", "population_growth",
        "life_expectancy",
    ]
    available = [c for c in feature_cols if c in panel]
    frame = panel.loc[
        (panel["year"] >= end_year - 9) & (panel["year"] <= end_year),
        ["country_code", "country_name", "region", "income_group"] + available
    ]
    summary = frame.groupby(
        ["country_code", "country_name", "region", "income_group"], as_index=False
    )[available].mean()
    return summary.dropna(subset=available), available


def cluster_countries(summary: pd.DataFrame, features: list[str], k: int, seed: int = 42):
    scaler = StandardScaler()
    scaled = scaler.fit_transform(summary[features])
    model = KMeans(n_clusters=k, random_state=seed, n_init=20)
    labels = model.fit_predict(scaled)
    pca = PCA(n_components=2, random_state=seed)
    coordinates = pca.fit_transform(scaled)
    silhouette = silhouette_score(scaled, labels)
    result = summary.copy()
    result["cluster"] = labels
    return result, pd.DataFrame(coordinates, columns=["PC1", "PC2"]), model, pca, silhouette
