"""Offline tests use small, explicitly artificial fixtures, never reported as ISOLET results."""

import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.datasets import make_classification

from isolet_n14.common import read_config
from isolet_n14.data import load_data, normalize_labels, smoke_subset
from isolet_n14.experiments import classification, classifiers


class DataTests(unittest.TestCase):
    def test_label_mapping(self):
        self.assertEqual(normalize_labels([1, "2.0", "'26'"]).tolist(), ["A", "B", "Z"])
        self.assertEqual(normalize_labels(["a", "Z"]).tolist(), ["A", "Z"])

    def test_invalid_targets_are_rejected(self):
        for values in [[0], [27], [1.5], [None], ["letter"], ["A", "2"]]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                normalize_labels(values)

    def test_load_retains_missing_but_rejects_inf(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "fixture.csv"
            pd.DataFrame({"f1": [1.0, np.nan], "f2": [3.0, 4.0], "letter": [1, 2]}).to_csv(path, index=False)
            X, y = load_data(path)
            self.assertEqual(int(X.isna().sum().sum()), 1)
            self.assertNotIn("letter", X)
            self.assertEqual(y.tolist(), ["A", "B"])
            pd.DataFrame({"f1": [np.inf], "letter": [1]}).to_csv(path, index=False)
            with self.assertRaises(ValueError):
                load_data(path)

    def test_smoke_sample_is_balanced_and_deterministic(self):
        X = pd.DataFrame({"f": range(120)})
        y = pd.Series(["A"] * 60 + ["B"] * 60)
        first, labels = smoke_subset(X, y)
        second, _ = smoke_subset(X, y)
        pd.testing.assert_frame_equal(first, second)
        self.assertEqual(labels.value_counts().tolist(), [20, 20])


class ExperimentTests(unittest.TestCase):
    def test_scaler_learns_only_training_data(self):
        config = read_config("configs/default.json")
        model = classifiers(config)["knn"]
        train = pd.DataFrame({"f": [0.0, 2.0, 4.0, 6.0, 8.0, 10.0]})
        model.fit(train, ["A", "A", "A", "B", "B", "B"])
        before = model.named_steps["scaler"].mean_.copy()
        model.predict(pd.DataFrame({"f": [1e9]}))
        np.testing.assert_allclose(before, [5.0])
        np.testing.assert_array_equal(before, model.named_steps["scaler"].mean_)

    def test_full_classification_contract_offline(self):
        config = read_config("configs/default.json")
        config["classifiers"]["random_forest"]["n_estimators"] = 5
        features, labels = make_classification(n_samples=100, n_features=8, n_informative=5,
                                               n_classes=2, random_state=42)
        X, y = pd.DataFrame(features), pd.Series(np.where(labels == 0, "A", "B"))
        with tempfile.TemporaryDirectory() as folder:
            result = classification(X, y, folder, config)
            self.assertEqual(len(result), 3)
            folds = pd.read_csv(Path(folder) / "fold_metrics.csv")
            self.assertEqual(len(folds), 15)
            for row in result:
                self.assertTrue(0 <= row["accuracy_mean"] <= 1)
                self.assertGreaterEqual(row["accuracy_std"], 0)
                self.assertGreater(row["fit_seconds_mean"], 0)
            predictions = pd.read_csv(Path(folder) / "knn_oof.csv")
            self.assertEqual(len(predictions), len(y))
            self.assertFalse(predictions.isna().any().any())


if __name__ == "__main__":
    unittest.main()
