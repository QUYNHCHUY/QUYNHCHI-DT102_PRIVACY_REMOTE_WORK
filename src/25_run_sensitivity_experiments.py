
import csv
import json
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "results" / "privacy_risk_comparison.csv"
OUTPUT_DIR = ROOT / "results" / "experiments"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def read_csv(path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, columns):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def sha256(path):
    h = hashlib.sha256()

    with path.open("rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)

    return h.hexdigest()


rows = read_csv(INPUT)

if len(rows) != 25:
    raise ValueError("Expected 25 privacy threats")

ids = [r["threat_id"] for r in rows]

if len(set(ids)) != 25:
    raise ValueError("Duplicate threat IDs found")

experiments = [
    ("run_01_conservative", 0),
    ("run_02_moderate", 1),
    ("run_03_optimistic", 2),
]

summary = []
manifest = []

for run_name, reduction in experiments:
    run_rows = []

    for row in rows:
        likelihood = int(row["baseline_likelihood"])
        impact = int(row["baseline_impact"])
        baseline = int(row["baseline_risk"])

        if baseline != likelihood * impact:
            raise ValueError(
                f"Invalid baseline for {row['threat_id']}"
            )

        has_controls = bool(
            row["proposed_control_ids"].strip()
        )

        if has_controls:
            improved_likelihood = max(
                1, likelihood - reduction
            )
        else:
            improved_likelihood = likelihood

        residual = improved_likelihood * impact

        run_rows.append({
            "run_name": run_name,
            "threat_id": row["threat_id"],
            "scenario": row["scenario"],
            "baseline_likelihood": likelihood,
            "baseline_impact": impact,
            "baseline_risk": baseline,
            "proposed_control_ids": row["proposed_control_ids"],
            "assumed_likelihood_reduction": reduction if has_controls else 0,
            "improved_likelihood": improved_likelihood,
            "improved_impact": impact,
            "residual_risk": residual,
            "assessment_type": "Hypothetical Sensitivity Analysis",
            "implementation_status": "Not Verified",
        })

    output_file = OUTPUT_DIR / f"{run_name}.csv"

    write_csv(
        output_file,
        run_rows,
        list(run_rows[0].keys())
    )

    baseline_total = sum(
        r["baseline_risk"] for r in run_rows
    )

    residual_total = sum(
        r["residual_risk"] for r in run_rows
    )

    reduction_pct = round(
        (baseline_total - residual_total)
        / baseline_total * 100,
        2
    )

    summary.append({
        "run_name": run_name,
        "assumed_likelihood_reduction": reduction,
        "threat_count": len(run_rows),
        "baseline_total": baseline_total,
        "residual_total": residual_total,
        "reduction_percent": reduction_pct,
    })

    manifest.append({
        "file": output_file.name,
        "sha256": sha256(output_file)
    })


summary_file = OUTPUT_DIR / "experiment_summary.csv"

write_csv(
    summary_file,
    summary,
    list(summary[0].keys())
)

manifest_file = OUTPUT_DIR / "experiment_manifest.json"

with manifest_file.open("w", encoding="utf-8") as f:
    json.dump(
        {
            "source_file": str(INPUT.relative_to(ROOT)),
            "source_sha256": sha256(INPUT),
            "method": "Deterministic sensitivity analysis",
            "implementation_verified": False,
            "experiments": manifest
        },
        f,
        indent=2
    )


print("=" * 60)
print("HOAN THANH 3 KICH BAN THI NGHIEM")
print("=" * 60)

for row in summary:
    print(
        f"{row['run_name']}: "
        f"Baseline={row['baseline_total']}, "
        f"Residual={row['residual_total']}, "
        f"Reduction={row['reduction_percent']}%"
    )

print(f"\nSummary: {summary_file}")
print(f"Manifest: {manifest_file}")
print("=" * 60)
