
import csv
from pathlib import Path
from collections import Counter, defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent

INPUT = (
    ROOT / "results" / "usability"
    / "internal_usability_checklist.csv"
)

OUTPUT = ROOT / "results" / "usability"
FIGURES = OUTPUT / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)

STATUSES = ["PASS", "FAIL", "NOT_VERIFIED"]
SCENARIOS = [
    "Video Meeting",
    "BYOD",
    "Cloud Storage"
]
CRITERIA = [f"C{i:02d}" for i in range(1, 6)]

with INPUT.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    rows = list(csv.DictReader(f))

if len(rows) != 45:
    raise ValueError("Expected 45 evaluation rows.")

by_scenario = defaultdict(Counter)
by_criterion = defaultdict(Counter)

for row in rows:
    status = row["result"].strip()

    if status not in STATUSES:
        raise ValueError(f"Invalid status: {status}")

    by_scenario[row["scenario"]][status] += 1
    by_criterion[row["criterion_id"]][status] += 1

def export_summary(filename, group_name, groups, data):
    path = OUTPUT / filename

    with path.open(
        "w", encoding="utf-8-sig", newline=""
    ) as f:
        writer = csv.writer(f)
        writer.writerow([
            group_name,
            "PASS",
            "FAIL",
            "NOT_VERIFIED",
            "TOTAL",
            "PASS_PERCENT"
        ])

        for group in groups:
            counts = data[group]
            total = sum(counts.values())
            percent = (
                counts["PASS"] / total * 100
                if total else 0
            )

            writer.writerow([
                group,
                counts["PASS"],
                counts["FAIL"],
                counts["NOT_VERIFIED"],
                total,
                round(percent, 2)
            ])

    return path

scenario_csv = export_summary(
    "usability_by_scenario.csv",
    "scenario",
    SCENARIOS,
    by_scenario
)

criterion_csv = export_summary(
    "usability_by_criterion.csv",
    "criterion_id",
    CRITERIA,
    by_criterion
)

def create_chart(labels, data, title, filename):
    x = list(range(len(labels)))
    bottoms = [0] * len(labels)

    fig, ax = plt.subplots(figsize=(10, 5.5))

    colors = {
        "PASS": "#2e8b57",
        "FAIL": "#d9534f",
        "NOT_VERIFIED": "#a0a0a0"
    }

    for status in STATUSES:
        values = [
            data[label][status]
            for label in labels
        ]

        ax.bar(
            x,
            values,
            bottom=bottoms,
            label=status,
            color=colors[status]
        )

        bottoms = [
            a + b
            for a, b in zip(bottoms, values)
        ]

    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("Number of criteria")
    ax.set_title(title)
    ax.legend()
    ax.grid(axis="y", alpha=0.2)

    fig.tight_layout()

    path = FIGURES / filename
    fig.savefig(path, dpi=200)
    plt.close(fig)

    return path

scenario_fig = create_chart(
    SCENARIOS,
    by_scenario,
    "Internal Usability Review by Scenario",
    "usability_by_scenario.png"
)

criterion_fig = create_chart(
    CRITERIA,
    by_criterion,
    "Internal Usability Review by Criterion",
    "usability_by_criterion.png"
)

overall = Counter(
    row["result"].strip()
    for row in rows
)

print("=" * 60)
print("INTERNAL USABILITY VISUALIZATION")
print("=" * 60)
print(f"Total: {len(rows)}")
print(f"PASS: {overall['PASS']}")
print(f"FAIL: {overall['FAIL']}")
print(f"NOT_VERIFIED: {overall['NOT_VERIFIED']}")

print("\nBy scenario:")
for scenario in SCENARIOS:
    counts = by_scenario[scenario]
    print(
        f"{scenario}: "
        f"PASS={counts['PASS']}, "
        f"FAIL={counts['FAIL']}, "
        f"NOT_VERIFIED={counts['NOT_VERIFIED']}"
    )

print("\nFiles created:")
for path in [
    scenario_csv,
    criterion_csv,
    scenario_fig,
    criterion_fig
]:
    print(path)

print("=" * 60)
