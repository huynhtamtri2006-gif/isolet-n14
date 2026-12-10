"""Check files Git would publish; never print the contents of possible secrets."""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = (".venv/", ".tools/", ".codex_pdf_tools/", "docs/private/", "data/raw/", "data/processed/",
           "results/runs/", ".aws/", ".codex/", ".agents/", "submission/")
ALLOW = {"data/raw/.gitkeep", "data/processed/.gitkeep", "results/runs/.gitkeep"}
SECRET_PATTERNS = [
    re.compile(rb"gh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(rb"github_pat_[A-Za-z0-9_]{40,}"),
    re.compile(rb"AKIA[0-9A-Z]{16}"),
    re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(rb"(?i)(?:api_key|password|secret|access_token)\s*[:=]\s*[\"'][^\"'\r\n]{8,}[\"']")
]


def check_files(paths):
    errors = []
    for relative in paths:
        path = ROOT / relative
        if not path.is_file():
            continue
        name = relative.replace("\\", "/")
        if name not in ALLOW and (name.startswith(PRIVATE) or name.startswith(".env") and name != ".env.example"
                                   or path.suffix.lower() in {".joblib", ".pkl", ".pickle", ".pem", ".key"}
                                   or ("/" not in name and path.suffix.lower() == ".pdf")):
            errors.append(f"Private/generated file tracked: {name}")
        if path.stat().st_size >= 10 * 1024 * 1024:
            errors.append(f"File >=10 MiB requires external storage review: {name}")
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".pdf", ".ico"}:
            continue
        content = path.read_bytes()
        if any(pattern.search(content) for pattern in SECRET_PATTERNS):
            errors.append(f"Possible secret, inspect locally: {name}")
        if re.search(rb"[A-Za-z]:\\(?:Users|ML BAI)", content):
            errors.append(f"Machine-specific absolute path: {name}")
    return errors


def main():
    # Only trust this explicitly selected checkout, without a global Git change.
    tracked = subprocess.run(["git", "-c", f"safe.directory={ROOT}", "ls-files", "-z"],
                             cwd=ROOT, capture_output=True, check=True).stdout
    paths = [name for name in tracked.decode("utf-8").split("\0") if name]
    if not paths:
        raise SystemExit("No staged/tracked files. Stage reviewed files before running this check.")
    errors = check_files(paths)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        raise SystemExit(1)
    total = sum((ROOT / name).stat().st_size for name in paths if (ROOT / name).is_file())
    print(f"PASS: {len(paths)} tracked files, {total / 1024 / 1024:.2f} MiB; no matched secret signatures.")
    print("This heuristic does not replace manual review of the staged diff.")


if __name__ == "__main__":
    main()
