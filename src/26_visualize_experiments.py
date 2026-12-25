
import csv
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent

INPUT = (
    ROOT / "results" / "experiments"
    / "experiment_summary.csv"
)

OUTPUT = (
    ROOT / "results" / "figures"
    / "three_scenario_comparison.png"
)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with INPUT.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

if len(rows) != 3:
    raise ValueError("Expected exactly 3 scenarios")

labels = [
    "Conservative",
    "Moderate",
    "Optimistic"
]

baseline = [int(r["baseline_total"]) for r in rows]
residual = [int(r["residual_total"]) for r in rows]
reduction = [float(r["reduction_percent"]) for r in rows]

x = list(range(3))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))

bars1 = ax.bar(
    [i - width / 2 for i in x],
    baseline,
    width,
    label="Baseline"
)

bars2 = ax.bar(
    [i + width / 2 for i in x],
    residual,
    width,
    label="Hypothetical residual"
)

ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylabel("Sum of risk scores")
ax.set_title(
    "Sensitivity Analysis: Three Hypothetical Scenarios"
)
ax.legend()
ax.grid(axis="y", alpha=0.2)

for bar in list(bars1) + list(bars2):
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height + 4,
        f"{height:.0f}",
        ha="center"
    )

for i, percent in enumerate(reduction):
    ax.text(
        i,
        max(baseline[i], residual[i]) + 22,
        f"Assumed reduction: {percent:.2f}%",
        ha="center",
        fontsize=9
    )

ax.set_ylim(0, 380)
fig.tight_layout()

fig.savefig(OUTPUT, dpi=300)
plt.close(fig)

print("=" * 60)
print("HOAN THANH BIEU DO 3 KICH BAN")
print(f"File ket qua: {OUTPUT}")
print("=" * 60)
