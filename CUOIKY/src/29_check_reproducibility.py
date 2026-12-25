
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SCRIPT = ROOT / "src" / "23_calculate_improved_risk.py"
OUTPUT = ROOT / "results" / "privacy_risk_comparison.csv"

RESULT_DIR = ROOT / "results" / "reproducibility"
RESULT_DIR.mkdir(parents=True, exist_ok=True)


def sha256(path):
    h = hashlib.sha256()

    with path.open("rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)

    return h.hexdigest()


def get_totals(path):
    with path.open(
        "r", encoding="utf-8-sig", newline=""
    ) as f:
        rows = list(csv.DictReader(f))

    return {
        "threat_count": len(rows),
        "baseline_total": sum(
            int(r["baseline_risk"]) for r in rows
        ),
        "residual_total": sum(
            int(r["residual_risk"]) for r in rows
        ),
    }


runs = []

for i in range(1, 4):
    completed = subprocess.run(
        [sys.executable, str(SCRIPT)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )

    if not OUTPUT.exists():
        raise FileNotFoundError(OUTPUT)

    copied = RESULT_DIR / f"repeat_run_{i:02d}.csv"
    copied.write_bytes(OUTPUT.read_bytes())

    totals = get_totals(copied)

    runs.append({
        "run": i,
        "sha256": sha256(copied),
        **totals,
        "file": copied.name,
    })

    print(
        f"Run {i}: "
        f"Baseline={totals['baseline_total']}, "
        f"Residual={totals['residual_total']}, "
        f"SHA256={runs[-1]['sha256'][:16]}..."
    )


hashes = {r["sha256"] for r in runs}

reproducible = len(hashes) == 1

report = {
    "test_type": "Deterministic repeatability",
    "script": str(SCRIPT.relative_to(ROOT)),
    "python_version": sys.version,
    "run_count": len(runs),
    "identical_output_hashes": reproducible,
    "runs": runs,
    "limitations": [
        "Tests repeated execution on the same machine.",
        "Does not prove cross-platform reproducibility.",
        "Does not validate risk scoring assumptions.",
        "Does not verify actual control effectiveness."
    ],
}

report_path = RESULT_DIR / "repeatability_report.json"

with report_path.open("w", encoding="utf-8") as f:
    json.dump(
        report,
        f,
        indent=2,
        ensure_ascii=False
    )

print("=" * 60)
print("REPRODUCIBILITY CHECK")
print("=" * 60)
print(f"Runs: {len(runs)}")
print(f"Identical hashes: {reproducible}")
print(f"Report: {report_path}")

if reproducible:
    print("RESULT: PASS")
else:
    print("RESULT: FAIL")

print("=" * 60)
