
import csv
from pathlib import Path
from collections import Counter

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "results" / "privacy_risk_comparison.csv"
OUTPUT_DIR = ROOT / "results" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

with INPUT.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

if len(rows) != 25:
    raise ValueError("Expected exactly 25 threats")

levels = ["Low", "Medium", "High", "Very High"]

baseline = Counter(r["baseline_level"] for r in rows)
residual = Counter(r["residual_level"] for r in rows)

x = list(range(len(levels)))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(
    [i - width / 2 for i in x],
    [baseline[level] for level in levels],
    width,
    label="Baseline"
)

ax.bar(
    [i + width / 2 for i in x],
    [residual[level] for level in levels],
    width,
    label="Improved scenario (hypothetical)"
)

ax.set_xticks(x)
ax.set_xticklabels(levels)
ax.set_ylabel("Number of privacy threats")
ax.set_title("Baseline vs Hypothetical Residual Risk")
ax.legend()
ax.grid(axis="y", alpha=0.2)

fig.tight_layout()

chart_path = OUTPUT_DIR / "baseline_vs_residual.png"

fig.savefig(chart_path, dpi=300)
plt.close(fig)

baseline_scores = [int(r["baseline_risk"]) for r in rows]
residual_scores = [int(r["residual_risk"]) for r in rows]

fig, ax = plt.subplots(figsize=(12, 6))

ids = [r["threat_id"] for r in rows]
positions = list(range(len(ids)))

ax.plot(positions, baseline_scores, marker="o", label="Baseline")
ax.plot(
    positions,
    residual_scores,
    marker="s",
    label="Hypothetical residual"
)

ax.set_xticks(positions)
ax.set_xticklabels(ids, rotation=90)
ax.set_ylabel("Risk score (Likelihood x Impact)")
ax.set_xlabel("Threat ID")
ax.set_title("Risk Scores Across 25 Privacy Threats")
ax.legend()
ax.grid(alpha=0.2)

fig.tight_layout()

detail_path = OUTPUT_DIR / "risk_scores_by_threat.png"

fig.savefig(detail_path, dpi=300)
plt.close(fig)

print("HOAN THANH TAO BIEU DO")
print(f"1. {chart_path}")
print(f"2. {detail_path}")
