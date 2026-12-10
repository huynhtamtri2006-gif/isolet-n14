"""Copy a completed full-data run to versioned, small reviewable artifacts."""

import argparse
import json
import shutil
from pathlib import Path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--name", required=True, help="New folder name under results/published")
    args = parser.parse_args(argv)
    if Path(args.name).name != args.name or args.name in {".", ".."}:
        parser.error("--name must be a single folder name")
    completed = json.loads((args.run / "completed.json").read_text(encoding="utf-8"))
    run = json.loads((args.run / "run.json").read_text(encoding="utf-8"))
    if completed.get("status") != "completed" or completed.get("scope") != "full_dataset" or run.get("scope") != "full_dataset":
        parser.error("Only completed full-data runs can be published; smoke/partial runs are not accepted")
    destination = Path("results/published") / args.name
    if destination.exists():
        parser.error("Destination already exists; use a new name and review changes")
    # The 617x617 correlation matrix is reproducible; keep only its compact pair list.
    files = [path for path in args.run.rglob("*") if path.is_file() and path.name != "correlation.csv"]
    if any(path.suffix not in {".json", ".csv", ".png", ".md"} or path.stat().st_size >= 10 * 1024**2 for path in files):
        parser.error("Run contains an unexpected format or a file >=10 MiB; review manually")
    for path in files:
        target = destination / path.relative_to(args.run)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
    print(f"Published {len(files)} artifacts to {destination}; review tables and figures before committing.")


if __name__ == "__main__":
    main()
