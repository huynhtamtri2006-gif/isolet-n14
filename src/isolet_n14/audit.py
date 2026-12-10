"""Data inventory and seven distinct exploratory plot types."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.feature_selection import f_classif
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split

from .common import write_json


def audit_data(X, y, out, config):
    out = Path(out)
    figures = out / "figures"
    figures.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    inventory = X.describe().T
    inventory["dtype"] = X.dtypes.astype(str)
    inventory["unique"] = X.nunique()
    inventory["missing"] = X.isna().sum()
    inventory.to_csv(out / "inventory.csv", index_label="feature")
    counts = y.value_counts().sort_index()
    counts.rename("samples").to_csv(out / "class_counts.csv", index_label="letter")
    q1, q3 = X.quantile(0.25), X.quantile(0.75)
    flagged = X.lt(q1 - 1.5 * (q3 - q1)) | X.gt(q3 + 1.5 * (q3 - q1))
    summary = {
        "samples": len(X), "features": X.shape[1], "classes": y.nunique(),
        "missing_cells": int(X.isna().sum().sum()),
        "rows_with_missing": int(X.isna().any(axis=1).sum()),
        "duplicate_rows_including_target": int(X.assign(letter=y).duplicated().sum()),
        "constant_features": int((X.nunique() <= 1).sum()),
        "iqr_flagged_cells": int(flagged.sum().sum()),
        "rows_with_any_iqr_flag": int(flagged.any(axis=1).sum()),
        "rows_removed": 0,
        "outlier_policy": "Flag for inspection only; no unsupported deletion of acoustic observations.",
        "class_count_min": int(counts.min()), "class_count_max": int(counts.max()),
        "imbalance_ratio_max_min": float(counts.max() / counts.min())
    }
    write_json(out / "summary.json", summary)
    corr = X.corr()
    corr.to_csv(out / "correlation.csv", index_label="feature")
    left, right = np.where(np.triu(np.abs(corr.to_numpy()) > 0.9, k=1))
    pairs = pd.DataFrame({"feature_1": corr.index[left], "feature_2": corr.columns[right],
                          "pearson_r": corr.to_numpy()[left, right]})
    pairs.to_csv(out / "high_correlation_pairs.csv", index=False)

    # EDA ranking uses the same fixed training partition as the holdout experiment.
    train, _ = train_test_split(np.arange(len(X)), test_size=config["test_size"],
                                stratify=y, random_state=config["seed"])
    imputed = SimpleImputer(strategy="median").fit_transform(X.iloc[train])
    scores, _ = f_classif(imputed, y.iloc[train])
    ranking = pd.Series(np.nan_to_num(scores, nan=-1.0), index=X.columns).sort_values(ascending=False)
    ranking.rename("anova_f").to_csv(out / "feature_ranking_train_only.csv", index_label="feature")
    first = ranking.index[0]
    candidates = [name for name in ranking.index[1:] if abs(corr.loc[first, name]) < 0.9]
    second = candidates[0] if candidates else ranking.index[1]
    write_json(out / "scatter_selection.json", {
        "features": [first, second], "ranking_scope": "fixed 80% stratified training partition",
        "criterion": "highest ANOVA F, then next ranked feature with abs(full-data correlation) < 0.9",
        "use": "exploratory visualization only; classifiers retain all features"
    })

    def save(name, xlabel, ylabel):
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.tight_layout()
        plt.savefig(figures / name, dpi=130)
        plt.close()

    plt.figure(figsize=(11, 4))
    counts.plot.bar(color="#2563eb")
    plt.title("ISOLET: samples per letter")
    save("01_class_counts.png", "Letter", "Samples (count)")

    plt.figure(figsize=(7, 4))
    sns.histplot(X[first], bins=40)
    plt.title(f"Distribution of {first}")
    save("02_histogram.png", f"{first} (provided feature scale)", "Samples (count)")

    selected_letters = [letter for letter in ["B", "C", "D", "E", "G", "P", "T"] if letter in set(y)]
    subset = X.loc[y.isin(selected_letters), [first, second]].copy()
    subset["letter"] = y[y.isin(selected_letters)]
    plt.figure(figsize=(8, 4))
    sns.boxplot(data=subset, x="letter", y=first, order=selected_letters)
    save("03_boxplot.png", "Letter", f"{first} (provided feature scale)")

    plt.figure(figsize=(8, 4))
    sns.violinplot(data=subset, x="letter", y=second, order=selected_letters, cut=0)
    save("04_violin.png", "Letter", f"{second} (provided feature scale)")

    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=X.assign(letter=y), x=first, y=second, hue="letter",
                    hue_order=sorted(y.unique()), palette="husl", s=9, alpha=0.35, linewidth=0)
    plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left", ncol=2, fontsize=7)
    save("05_scatter.png", f"{first} (provided feature scale)", f"{second} (provided feature scale)")

    top = ranking.head(20).index
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr.loc[top, top], cmap="vlag", vmin=-1, vmax=1,
                cbar_kws={"label": "Pearson r (unitless)"})
    save("06_correlation.png", "Feature", "Feature")

    plt.figure(figsize=(8, 4))
    sns.ecdfplot(data=subset, x=first, hue="letter")
    save("07_ecdf.png", f"{first} (provided feature scale)", "Cumulative proportion (0-1)")
    return summary
