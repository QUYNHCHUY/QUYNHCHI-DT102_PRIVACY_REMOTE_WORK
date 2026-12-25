
from pathlib import Path
from collections import Counter
import csv

ROOT = Path(__file__).resolve().parent.parent

input_file = (
    ROOT / "data" / "linddun_oscal_mapping_verified.csv"
)

output_dir = ROOT / "results" / "mapping_audit"
output_dir.mkdir(parents=True, exist_ok=True)

with input_file.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    rows = list(csv.DictReader(f))

required_columns = [
    "threat_id",
    "scenario",
    "flow_id",
    "linddun_category",
    "control_id",
    "mapping_rationale",
    "implementation_status",
    "in_full_catalog",
    "catalog_status",
]

if not rows:
    raise SystemExit("ERROR: Mapping file is empty")

missing_columns = [
    col for col in required_columns
    if col not in rows[0]
]

if missing_columns:
    raise SystemExit(
        f"ERROR: Missing columns: {missing_columns}"
    )

status_counts = Counter(
    row["catalog_status"] for row in rows
)

implementation_counts = Counter(
    row["implementation_status"] for row in rows
)

missing_rationale = [
    row for row in rows
    if not row["mapping_rationale"].strip()
]

missing_control_id = [
    row for row in rows
    if not row["control_id"].strip()
]

duplicate_pairs = []
seen = set()

for row in rows:
    pair = (row["threat_id"], row["control_id"])

    if pair in seen:
        duplicate_pairs.append(pair)

    seen.add(pair)

unique_threats = {
    row["threat_id"] for row in rows
}

unique_controls = {
    row["control_id"] for row in rows
}

print("\nLINDDUN - OSCAL MAPPING AUDIT")
print("=" * 65)

print(f"Total mappings: {len(rows)}")
print(f"Unique threats: {len(unique_threats)}")
print(f"Unique controls: {len(unique_controls)}")

print("\nCatalog status:")
for status, count in sorted(status_counts.items()):
    print(f"  {status}: {count}")

print("\nImplementation status:")
for status, count in sorted(implementation_counts.items()):
    print(f"  {status}: {count}")

print("\nData quality:")
print(f"  Missing rationale: {len(missing_rationale)}")
print(f"  Missing control ID: {len(missing_control_id)}")
print(f"  Duplicate threat-control pairs: {len(duplicate_pairs)}")

summary = [
    ["metric", "value"],
    ["total_mappings", len(rows)],
    ["unique_threats", len(unique_threats)],
    ["unique_controls", len(unique_controls)],
    ["missing_rationale", len(missing_rationale)],
    ["missing_control_id", len(missing_control_id)],
    ["duplicate_pairs", len(duplicate_pairs)],
]

for status, count in sorted(status_counts.items()):
    summary.append([f"catalog_{status}", count])

output_file = output_dir / "mapping_audit_summary.csv"

with output_file.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.writer(f)
    writer.writerows(summary)

print("\nSaved:", output_file)
print("AUDIT COMPLETED")

if missing_control_id or duplicate_pairs:
    print("WARNING: Mapping identifiers need review")

if missing_rationale:
    print("WARNING: Mapping rationales need documentation")
