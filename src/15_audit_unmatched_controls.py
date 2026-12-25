import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data" / "linddun_oscal_mapping_final.csv"
OUTPUT = ROOT / "results" / "unmatched_controls_audit.json"


def read_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        columns = reader.fieldnames or []

    required = {"threat_id", "scenario", "control_id", "catalog_status"}
    missing = required - set(columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    return rows


rows = read_csv(INPUT)

unmatched = [
    {
        "threat_id": row["threat_id"],
        "scenario": row["scenario"],
        "control_id": row["control_id"],
        "catalog_status": row["catalog_status"],
        "review_status": row["review_status"],
        "mitigation_class": row["mitigation_class"],
        "implementation_status": row["implementation_status"],
        "action": "Review control identifier against authoritative NIST OSCAL source"
    }
    for row in rows
    if row["catalog_status"].strip() == "Not Found"
]

report = {
    "project": "DT102 Privacy Remote Work",
    "source_file": "data/linddun_oscal_mapping_final.csv",
    "total_mapping_rows": len(rows),
    "unmatched_mapping_rows": len(unmatched),
    "unique_unmatched_control_ids": sorted({
        row["control_id"] for row in unmatched
    }),
    "unmatched_mappings": unmatched,
    "note": (
        "Catalog presence, suitability, implementation, and effectiveness "
        "are distinct. Unmatched controls must not be counted as "
        "implemented or effective privacy controls."
    )
}

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

print("=" * 60)
print("OSCAL UNMATCHED CONTROL AUDIT")
print("=" * 60)
print("Source:", INPUT)
print("Total mapping rows:", len(rows))
print("Unmatched rows:", len(unmatched))
print("Unique unmatched IDs:", report["unique_unmatched_control_ids"])
print("Saved:", OUTPUT)
print("AUDIT COMPLETED")
