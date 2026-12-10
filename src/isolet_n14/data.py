"""Fetch the assigned OpenML dataset and validate its local CSV representation."""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.datasets import fetch_openml

from .common import sha256_file, write_json

TARGET = "letter"


def normalize_labels(values):
    """ISOLET codes 1..26 mean A..Z; also accept literal A..Z labels."""
    values = pd.Series(values).reset_index(drop=True)
    labels = values.astype(str).str.strip().str.strip("'").str.upper()
    if labels.isin(list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")).all():
        return labels.rename(TARGET)
    numeric = pd.to_numeric(labels, errors="coerce")
    if numeric.isna().any() or not numeric.between(1, 26).all() or not (numeric % 1 == 0).all():
        raise ValueError("Invalid ISOLET target: expected integers 1..26 or letters A..Z.")
    return numeric.astype(int).map(lambda value: chr(64 + value)).rename(TARGET)


def download(config, directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "isolet.csv"
    if destination.exists():
        raise FileExistsError(f"{destination} already exists; reuse it instead of overwriting it.")
    spec = config["dataset"]
    dataset = fetch_openml(name=spec["name"], version=spec["version"],
                          as_frame=True, parser="auto", data_home=str(directory / "openml-cache"))
    X = dataset.data.copy()
    y = normalize_labels(dataset.target)
    expected = (spec["expected_samples"], spec["expected_features"])
    if X.shape != expected or y.nunique() != spec["expected_classes"]:
        raise ValueError(f"Dataset mismatch: got {X.shape}, {y.nunique()} classes; expected {expected}, 26 classes.")
    if TARGET in X.columns:
        raise ValueError("Target column name collides with an input feature.")
    frame = X.reset_index(drop=True)
    frame[TARGET] = y
    frame.to_csv(destination, index=False)
    (directory / "openml_description.txt").write_text(dataset.DESCR, encoding="utf-8")
    write_json(directory / "source.json", {
        "name": spec["name"], "version": spec["version"],
        "data_id": dataset.details.get("id"), "samples": len(X),
        "features": X.shape[1], "classes": y.nunique(),
        "license_as_reported_by_openml": dataset.details.get("licence"),
        "sha256_csv": sha256_file(destination)
    })
    return destination


def load_data(path):
    frame = pd.read_csv(path)
    if TARGET not in frame:
        raise ValueError(f"Missing target column '{TARGET}'; run the download command first.")
    y = normalize_labels(frame.pop(TARGET))
    X = frame.apply(pd.to_numeric, errors="raise").astype(float)
    if X.empty or np.isinf(X.to_numpy()).any():
        raise ValueError("Empty dataset or infinite feature values.")
    if X.isna().all().any():
        raise ValueError("An entirely empty feature needs an explicit handling decision.")
    return X, y


def smoke_subset(X, y, per_class=20, seed=42):
    """A real-data subset for execution checks, never a final experiment."""
    indices = []
    for label in sorted(y.unique()):
        rows = y[y == label]
        indices.extend(rows.sample(n=min(per_class, len(rows)), random_state=seed).index)
    return X.loc[indices].reset_index(drop=True), y.loc[indices].reset_index(drop=True)
