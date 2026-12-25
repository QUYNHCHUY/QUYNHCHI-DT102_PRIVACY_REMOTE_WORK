
import csv
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = ROOT / "data" / "oscal_controls_clean.csv"
OUTPUT_FILE = ROOT / "results" / "data_quality_report.json"
MISSING_FILE = ROOT / "results" / "missing_descriptions.csv"

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with INPUT_FILE.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

ids = [row["control_id"].strip() for row in rows]
counts = Counter(ids)

duplicates = sorted([
    control_id
    for control_id, count in counts.items()
    if count > 1
])

missing_descriptions = [
    row for row in rows
    if not row["description"].strip()
]

missing_ids = [
    row for row in rows
    if not row["control_id"].strip()
]

missing_titles = [
    row for row in rows
    if not row["title"].strip()
]

parent_ids = set(ids)

invalid_parent_links = [
    row["control_id"]
    for row in rows
    if row["parent_id"].strip()
    and row["parent_id"].strip() not in parent_ids
]

families = sorted(set(row["family"] for row in rows))

report = {
    "dataset": "NIST SP 800-53 Rev.5 OSCAL Catalog",
    "total_records": len(rows),
    "main_controls": sum(
        not row["parent_id"].strip() for row in rows
    ),
    "enhancements": sum(
        bool(row["parent_id"].strip()) for row in rows
    ),
    "unique_control_ids": len(set(ids)),
    "duplicate_ids": duplicates,
    "missing_ids": len(missing_ids),
    "missing_titles": len(missing_titles),
    "missing_descriptions": len(missing_descriptions),
    "invalid_parent_links": invalid_parent_links,
    "family_count": len(families),
    "families": families
}

with OUTPUT_FILE.open("w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=4)

with MISSING_FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "control_id", "title", "family",
            "parent_id", "description", "is_enhancement"
        ]
    )
    writer.writeheader()
    writer.writerows(missing_descriptions)

print("===== DATA QUALITY REPORT =====")
print("Tong ban ghi:", report["total_records"])
print("Control chinh:", report["main_controls"])
print("Enhancements:", report["enhancements"])
print("ID duy nhat:", report["unique_control_ids"])
print("ID trung lap:", len(duplicates))
print("Thieu ID:", report["missing_ids"])
print("Thieu title:", report["missing_titles"])
print("Thieu description:", report["missing_descriptions"])
print("Parent khong hop le:", len(invalid_parent_links))
print("So family:", report["family_count"])
print("Da luu:", OUTPUT_FILE)
print("Danh sach thieu mo ta:", MISSING_FILE)
