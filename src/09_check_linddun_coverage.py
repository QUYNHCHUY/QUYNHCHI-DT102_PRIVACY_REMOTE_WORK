
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data" / "linddun_threat_register.csv"
OUTPUT = ROOT / "results" / "linddun_coverage_report.json"

CATEGORIES = [
    "Linking",
    "Identifying",
    "Non-repudiation",
    "Detecting",
    "Disclosure",
    "Unawareness",
    "Non-compliance"
]

with INPUT.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    reader = csv.DictReader(f)
    threats = list(reader)

required_columns = {
    "threat_id",
    "scenario",
    "flow_id",
    "linddun_category"
}

missing_columns = required_columns - set(reader.fieldnames or [])

if missing_columns:
    raise ValueError(
        f"Thieu cot: {sorted(missing_columns)}"
    )

if not threats:
    raise ValueError("Threat Register dang rong.")

counts = Counter(
    row["linddun_category"].strip()
    for row in threats
)

unknown = sorted(set(counts) - set(CATEGORIES))

if unknown:
    raise ValueError(
        f"Nhom LINDDUN khong hop le: {unknown}"
    )

coverage = {
    category: counts.get(category, 0)
    for category in CATEGORIES
}

covered = sum(
    1 for count in coverage.values()
    if count > 0
)

report = {
    "total_threats": len(threats),
    "total_categories": len(CATEGORIES),
    "covered_categories": covered,
    "category_coverage_percent": round(
        covered / len(CATEGORIES) * 100, 2
    ),
    "category_counts": coverage,
    "missing_categories": [
        category
        for category, count in coverage.items()
        if count == 0
    ],
    "interpretation": (
        "Category representation only; "
        "not proof of complete threat coverage."
    )
}

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", encoding="utf-8") as f:
    json.dump(report, f, indent=4, ensure_ascii=False)

print("===== LINDDUN COVERAGE REPORT =====")
print("Tong so threat:", len(threats))

for category, count in coverage.items():
    print(f"{category}: {count}")

print(
    "Do bao phu nhom LINDDUN:",
    f"{covered}/{len(CATEGORIES)}",
    f"({report['category_coverage_percent']}%)"
)

print("Da luu:", OUTPUT)
