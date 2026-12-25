
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RISK_FILE = ROOT / "data" / "privacy_risk_assessment_updated.csv"
MAPPING_FILE = ROOT / "data" / "linddun_oscal_mapping_verified.csv"


def read_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Khong tim thay file: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


risk_columns, risks = read_csv(RISK_FILE)
mapping_columns, mappings = read_csv(MAPPING_FILE)

print("=" * 60)
print("KIEM TRA DU LIEU DAU VAO IMPROVED RISK")
print("=" * 60)

print(f"\nSo gia thuyet: {len(risks)}")
print(f"So anh xa NIST OSCAL: {len(mappings)}")

print("\nCAC COT TRONG FILE MAPPING:")
for col in mapping_columns:
    print(" -", col)

print("\nPHAN BO TINH TRANG ANH XA:")

status_columns = [
    col for col in mapping_columns
    if "status" in col.lower()
    or "verification" in col.lower()
    or "source" in col.lower()
]

for col in status_columns:
    counts = Counter(
        (row.get(col) or "").strip()
        for row in mappings
    )

    print(f"\n{col}:")
    for value, count in counts.items():
        print(f"  {value or '(trong)'}: {count}")

print("\nCAC GIA THUYET CO TRONG BANG RISK:")
for row in risks:
    print(
        row["threat_id"],
        "| Baseline:",
        row["baseline_risk"],
        "| Controls:",
        row.get("proposed_control_ids", "")
    )

print("\nHOAN THANH KIEM TRA")
