"""Fixed-parameter baselines, validation curves and transductive clustering.

All learned preprocessing belongs to a freshly fitted pipeline in each split.
Clustering fold metrics describe refits on the 4/5 subsets, NOT held-out prediction.
"""

import time
import warnings
import inspect
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.base import clone
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.ensemble import RandomForestClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, adjusted_rand_score, classification_report,
                             confusion_matrix, davies_bouldin_score, f1_score,
                             normalized_mutual_info_score, silhouette_score)
from sklearn.model_selection import StratifiedKFold, train_test_split, validation_curve
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from .common import write_json


def preprocessing():
    return [("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())]


def classifiers(config):
    spec = config["classifiers"]
    logistic_params = dict(spec["logistic_regression"])
    # sklearn 1.10 introduced alpha=1/C; older supported versions use C.
    if "alpha" in inspect.signature(LogisticRegression).parameters and "C" in logistic_params:
        logistic_params["alpha"] = 1.0 / logistic_params.pop("C")
    models = {
        "logistic_regression": LogisticRegression(**logistic_params, random_state=config["seed"]),
        "knn": KNeighborsClassifier(**spec["knn"], n_jobs=config["n_jobs"]),
        "random_forest": RandomForestClassifier(**spec["random_forest"],
                                                 random_state=config["seed"], n_jobs=config["n_jobs"])
    }
    return {name: Pipeline(preprocessing() + [("model", model)]) for name, model in models.items()}


def splitter(config):
    return StratifiedKFold(n_splits=config["cv_folds"], shuffle=True, random_state=config["seed"])


def summarize(frame, groups, columns):
    result = frame.groupby(groups)[columns].agg(["mean", "std"]).reset_index()
    result.columns = ["_".join(filter(None, value)) if isinstance(value, tuple) else value
                      for value in result.columns]
    return result


def classification(X, y, out, config):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    train, test = train_test_split(np.arange(len(X)), test_size=config["test_size"],
                                   stratify=y, random_state=config["seed"])
    records, holdouts = [], []
    letters = sorted(y.unique())
    models = classifiers(config)
    write_json(out / "resolved_model_parameters.json", {
        name: pipeline.named_steps["model"].get_params(deep=False) for name, pipeline in models.items()
    })
    for name, pipeline in models.items():
        print(f"Classification: {name}", flush=True)
        oof = np.empty(len(y), dtype=object)
        for fold, (tr, va) in enumerate(splitter(config).split(X, y), start=1):
            model = clone(pipeline)
            start = time.perf_counter()
            # Fail instead of silently reporting an unconverged baseline.
            with warnings.catch_warnings():
                warnings.simplefilter("error", ConvergenceWarning)
                model.fit(X.iloc[tr], y.iloc[tr])
            fit_seconds = time.perf_counter() - start
            start = time.perf_counter()
            pred = model.predict(X.iloc[va])
            predict_seconds = time.perf_counter() - start
            train_pred = model.predict(X.iloc[tr])
            oof[va] = pred
            records.append({
                "model": name, "fold": fold,
                "accuracy": accuracy_score(y.iloc[va], pred),
                "macro_f1": f1_score(y.iloc[va], pred, average="macro", zero_division=0),
                "train_accuracy": accuracy_score(y.iloc[tr], train_pred),
                "fit_seconds": fit_seconds, "predict_seconds": predict_seconds
            })
        pd.DataFrame({"actual": y, "oof_prediction": oof}).to_csv(out / f"{name}_oof.csv", index=False)
        pd.DataFrame(classification_report(y, oof, output_dict=True, zero_division=0)).T.to_csv(
            out / f"{name}_classification_report.csv", index_label="letter_or_average")
        matrix = confusion_matrix(y, oof, labels=letters)
        pd.DataFrame(matrix, index=letters, columns=letters).to_csv(out / f"{name}_confusion.csv")
        plt.figure(figsize=(11, 9))
        sns.heatmap(matrix / matrix.sum(axis=1, keepdims=True), vmin=0, vmax=1,
                    xticklabels=letters, yticklabels=letters, cmap="Blues",
                    cbar_kws={"label": "Row proportion (0-1)"})
        plt.xlabel("Predicted letter (out-of-fold)")
        plt.ylabel("Actual letter")
        plt.title(f"{name}: 5-fold out-of-fold confusion")
        plt.tight_layout()
        plt.savefig(out / f"{name}_confusion.png", dpi=130)
        plt.close()
        model = clone(pipeline)
        start = time.perf_counter()
        with warnings.catch_warnings():
            warnings.simplefilter("error", ConvergenceWarning)
            model.fit(X.iloc[train], y.iloc[train])
        fit_seconds = time.perf_counter() - start
        pred = model.predict(X.iloc[test])
        holdouts.append({"model": name, "holdout_accuracy": accuracy_score(y.iloc[test], pred),
                         "holdout_macro_f1": f1_score(y.iloc[test], pred, average="macro", zero_division=0),
                         "holdout_fit_seconds": fit_seconds})
        pd.DataFrame(records).to_csv(out / "fold_metrics.csv", index=False)
    metrics = ["accuracy", "macro_f1", "train_accuracy", "fit_seconds", "predict_seconds"]
    summary = summarize(pd.DataFrame(records), ["model"], metrics)
    summary = summary.merge(pd.DataFrame(holdouts), on="model")
    summary["holdout_minus_cv_accuracy"] = summary["holdout_accuracy"] - summary["accuracy_mean"]
    summary.to_csv(out / "summary.csv", index=False)
    return summary.to_dict(orient="records")


def curve(X, y, out, config):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    # Keep the fixed holdout out of this exploratory hyperparameter sweep.
    X_train, _, y_train, _ = train_test_split(X, y, test_size=config["test_size"],
                                             stratify=y, random_state=config["seed"])
    neighbors = config["validation_neighbors"]
    minimum_training_size = len(X_train) - int(np.ceil(len(X_train) / config["cv_folds"]))
    if max(neighbors) > minimum_training_size:
        raise ValueError("A candidate k exceeds the number of available training samples.")
    train, valid = validation_curve(classifiers(config)["knn"], X_train, y_train,
                                    param_name="model__n_neighbors", param_range=neighbors,
                                    cv=splitter(config), scoring="accuracy", n_jobs=config["n_jobs"],
                                    error_score="raise")
    rows = []
    for index, k in enumerate(neighbors):
        for fold in range(config["cv_folds"]):
            rows.append({"neighbors": k, "fold": fold + 1,
                         "train_accuracy": train[index, fold], "accuracy": valid[index, fold]})
    pd.DataFrame(rows).to_csv(out / "fold_metrics.csv", index=False)
    table = summarize(pd.DataFrame(rows), ["neighbors"], ["train_accuracy", "accuracy"])
    table.to_csv(out / "summary.csv", index=False)
    plt.figure(figsize=(8, 5))
    for values, label in [(train, "Training"), (valid, "Validation")]:
        mean, sd = values.mean(axis=1), values.std(axis=1, ddof=1)
        plt.plot(neighbors, mean, marker="o", label=label)
        plt.fill_between(neighbors, mean - sd, mean + sd, alpha=0.15)
    plt.xlabel("Number of neighbors k (count)")
    plt.ylabel("Accuracy (0-1), mean +/- sample SD over 5 folds")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out / "validation_curve.png", dpi=130)
    plt.close()
    return table.to_dict(orient="records")


def clustering(X, y, out, config):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for fold, (train, _) in enumerate(splitter(config).split(X, y), start=1):
        prep = Pipeline(preprocessing())
        start = time.perf_counter()
        features = prep.fit_transform(X.iloc[train])
        preprocessing_seconds = time.perf_counter() - start
        actual = y.iloc[train].reset_index(drop=True)
        for k in config["cluster_counts"]:
            if not 2 <= k < len(train):
                raise ValueError("Cluster count must be between 2 and number of training samples minus 1.")
            algorithms = {
                "kmeans": KMeans(n_clusters=k, n_init=10, random_state=config["seed"]),
                "agglomerative": AgglomerativeClustering(n_clusters=k, linkage="ward")
            }
            for name, estimator in algorithms.items():
                print(f"Clustering: {name}, k={k}, fold={fold}", flush=True)
                start = time.perf_counter()
                labels = estimator.fit_predict(features)  # Never pass actual letter labels to fit.
                fit_seconds = time.perf_counter() - start
                sample_size = min(len(features), config["silhouette_sample_size"])
                n_labels = len(np.unique(labels))
                if not 2 <= n_labels < len(features):
                    raise ValueError("Degenerate clustering; internal metrics are undefined.")
                rows.append({
                    "model": name, "clusters": k, "fold": fold,
                    "scope": "internal_metrics_on_refitted_4_of_5_subset",
                    "silhouette": silhouette_score(features, labels, sample_size=sample_size,
                                                     random_state=config["seed"]),
                    "davies_bouldin": davies_bouldin_score(features, labels),
                    "ari": adjusted_rand_score(actual, labels),
                    "nmi": normalized_mutual_info_score(actual, labels),
                    "fit_seconds": fit_seconds, "preprocessing_seconds": preprocessing_seconds,
                    "silhouette_sample_size": sample_size
                })
                if k == 26:
                    table = pd.crosstab(actual, labels).reindex(sorted(y.unique()), fill_value=0)
                    table.to_csv(out / f"{name}_k26_fold{fold}_letter_cluster_counts.csv")
                    proportions = table.div(table.sum(axis=1), axis=0)
                    proportions.to_csv(out / f"{name}_k26_fold{fold}_letter_cluster_proportions.csv")
                    if fold == 1:
                        focus = proportions.loc[[v for v in ["B", "C", "D", "E", "G", "P", "T"]
                                                  if v in proportions.index]]
                        plt.figure(figsize=(11, 4))
                        sns.heatmap(focus, cmap="Blues", vmin=0, vmax=1,
                                    cbar_kws={"label": "Within-letter proportion (0-1)"})
                        plt.xlabel("Cluster ID (arbitrary, not a letter)")
                        plt.ylabel("Actual letter")
                        plt.tight_layout()
                        plt.savefig(out / f"{name}_similar_letters.png", dpi=130)
                        plt.close()
                pd.DataFrame(rows).to_csv(out / "fold_metrics.csv", index=False)
    summary = summarize(pd.DataFrame(rows), ["model", "clusters"],
                        ["silhouette", "davies_bouldin", "ari", "nmi", "fit_seconds", "preprocessing_seconds"])
    summary.to_csv(out / "summary.csv", index=False)
    write_json(out / "interpretation.json", {
        "evaluation": "Transductive refits on five 4/5 subsets, not held-out predictive CV.",
        "label_usage": "Stratification and post-hoc ARI/NMI/crosstabs only; never in clustering fit.",
        "selection": "Compare internal metrics and runtime across k; ARI/NMI are post-hoc, not a k selector.",
        "warning": "Cluster identifiers are arbitrary; compare distributions, not numeric IDs across refits."
    })
    return summary.to_dict(orient="records")
