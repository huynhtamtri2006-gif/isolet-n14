"""Command-line entry point; no credentials or absolute workstation paths needed."""

import argparse
import json
from pathlib import Path

from threadpoolctl import threadpool_limits

from .common import read_config, record_run
from .data import download, load_data, smoke_subset


def main(argv=None):
    parser = argparse.ArgumentParser(description="ISOLET N14: reproducible data audit and experiments")
    parser.add_argument("command", choices=["download", "audit", "classify", "curve", "cluster"])
    parser.add_argument("--config", type=Path, default=Path("configs/default.json"))
    parser.add_argument("--data", type=Path, default=Path("data/raw/isolet.csv"))
    parser.add_argument("--out", type=Path, help="New, empty output directory; previous runs are never overwritten")
    parser.add_argument("--smoke", action="store_true", help="20 actual samples per class; NOT final results")
    args = parser.parse_args(argv)
    config = read_config(args.config)
    if args.command == "download":
        if args.data.name != "isolet.csv":
            parser.error("download saves isolet.csv; specify --data <directory>/isolet.csv")
        if args.smoke or args.out:
            parser.error("download does not accept --smoke or --out")
        print(download(config, args.data.parent))
        return
    if not args.data.is_file():
        parser.error(f"Data not found: {args.data}. Run 'isolet download' first.")
    out = args.out or Path("results/runs") / args.command
    if out.exists() and any(out.iterdir()):
        parser.error(f"Output directory is not empty: {out}. Choose a different --out.")
    X, y = load_data(args.data)
    spec = config["dataset"]
    if X.shape != (spec["expected_samples"], spec["expected_features"]) or y.nunique() != spec["expected_classes"]:
        parser.error("Local data does not match the assigned ISOLET dimensions/classes.")
    if args.smoke:
        X, y = smoke_subset(X, y, seed=config["seed"])
        config["cluster_counts"] = [5, 26]
        config["classifiers"]["random_forest"]["n_estimators"] = 30
    out.mkdir(parents=True, exist_ok=True)
    record_run(out, config, X, args.command, args.smoke, args.data)
    from .audit import audit_data
    from .experiments import classification, clustering, curve
    commands = {"audit": audit_data, "classify": classification, "curve": curve, "cluster": clustering}
    with threadpool_limits(limits=config["native_threads"]):
        result = commands[args.command](X, y, out, config)
    # Only written on success. A failed/partial run must never look completed.
    from .common import write_json
    write_json(out / "completed.json", {"status": "completed", "command": args.command,
                                        "scope": "smoke_subset_not_final_results" if args.smoke else "full_dataset"})
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
