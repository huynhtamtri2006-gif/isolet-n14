"""Portable configuration, provenance and output helpers."""

import hashlib
import importlib.metadata
import json
import platform
from datetime import datetime, timezone
from pathlib import Path


def read_config(path):
    config = json.loads(Path(path).read_text(encoding="utf-8"))
    if config["cv_folds"] != 5:
        raise ValueError("The N14 assignment requires 5 folds.")
    return config


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def record_run(out, config, X, command, smoke, source):
    """Record settings and dataset identity, without usernames or absolute paths."""
    versions = {name: importlib.metadata.version(name) for name in
                ["numpy", "pandas", "scikit-learn", "matplotlib", "seaborn", "joblib", "threadpoolctl"]}
    write_json(Path(out) / "run.json", {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "command": command,
        "scope": "smoke_subset_not_final_results" if smoke else "full_dataset",
        "samples": len(X), "features": X.shape[1],
        "python": platform.python_version(), "versions": versions,
        "config": config,
        "data_sha256": sha256_file(source),
        "notes": "Fixed baseline parameters; no hyperparameter optimization performed."
    })
