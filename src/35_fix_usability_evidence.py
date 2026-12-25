
import csv
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FILE = (
    ROOT / "results"
    / "usability"
    / "internal_usability_checklist.csv"
)

BACKUP = FILE.with_name(
    "internal_usability_checklist_backup.csv"
)

# Read existing evaluation
with FILE.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    rows = list(reader)

# Locate exactly G06 - C05
matches = [
    row for row in rows
    if row["guide_id"] == "G06"
    and row["criterion_id"] == "C05"
]

if len(matches) != 1:
    raise ValueError(
        f"Expected one G06-C05 row, found {len(matches)}"
    )

target = matches[0]

if target["evidence_or_reason"].strip() != "v":
    raise ValueError(
        "Evidence is no longer 'v'. "
        "Review the file before making changes."
    )

# Back up the original file
shutil.copy2(FILE, BACKUP)

# Replace placeholder with a substantive rationale
target["evidence_or_reason"] = (
    "Huong dan lien quan den nguy co giam sat qua muc "
    "va thu thap du lieu ca nhan khong can thiet "
    "tren thiet bi BYOD."
)

# Save corrected evaluation
with FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f, fieldnames=fields
    )
    writer.writeheader()
    writer.writerows(rows)

print("=" * 60)
print("USABILITY EVIDENCE CORRECTION")
print("=" * 60)
print("Guide: G06")
print("Criterion: C05")
print(f"Result: {target['result']}")
print("Old evidence: v")
print(
    "New evidence:",
    target["evidence_or_reason"]
)
print(f"\nTotal rows preserved: {len(rows)}")
print(f"Backup: {BACKUP}")
print(f"Updated file: {FILE}")
print("=" * 60)
