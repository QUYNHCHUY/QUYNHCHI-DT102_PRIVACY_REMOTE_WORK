
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data" / "linddun_oscal_mapping_verified.csv"
OUTPUT = ROOT / "results" / "unmatched_controls_audit.json"

with INPUT.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

unmatched = [
    {
        "threat_id": row["threat_id"],
        "scenario": row["scenario"],
        "control_id": row["control_id"],
        "status": "Unverified",
        "action": "Review against authoritative NIST source"
    }
    for row in rows
    if row["catalog_status"] == "Not Found"
]

report = {
    "project": "DT102 Privacy Remote Work",
    "total_mapping_rows": len(rows),
    "unmatched_mapping_rows": len(unmatched),
    "unique_unmatched_control_ids": sorted(
        {row["control_id"] for row in unmatched}
    ),
    "unmatched_mappings": unmatched,
    "note": (
        "Unverified mappings must not be counted as "
        "implemented or effective privacy controls."
    )
}

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

print("===== OSCAL MAPPING AUDIT =====")
print("Total mapping rows:", len(rows))
print("Unmatched rows:", len(unmatched))
print(
    "Unmatched control IDs:",
    report["unique_unmatched_control_ids"]
)
print("Saved:", OUTPUT)
