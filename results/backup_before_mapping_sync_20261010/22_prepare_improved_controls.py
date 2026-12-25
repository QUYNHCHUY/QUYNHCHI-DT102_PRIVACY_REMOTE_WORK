
import csv
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent

RISK_FILE = ROOT / "data" / "privacy_risk_assessment_updated.csv"
MAPPING_FILE = ROOT / "data" / "linddun_oscal_mapping_verified.csv"

OUTPUT_FILE = ROOT / "data" / "improved_controls_proposed.csv"


def read_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Khong tim thay: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


risks = read_csv(RISK_FILE)
mappings = read_csv(MAPPING_FILE)

valid_controls = defaultdict(set)
unverified_controls = defaultdict(set)

for row in mappings:
    threat_id = row["threat_id"].strip()
    control_id = row["control_id"].strip()
    catalog_status = row["catalog_status"].strip()

    if catalog_status in ("Privacy Baseline", "Full Catalog Only"):
        valid_controls[threat_id].add(control_id)

    elif catalog_status == "Not Found":
        unverified_controls[threat_id].add(control_id)


output_rows = []

for risk in risks:
    threat_id = risk["threat_id"].strip()

    controls = sorted(valid_controls[threat_id])
    not_found = sorted(unverified_controls[threat_id])

    output_rows.append({
        "threat_id": threat_id,
        "scenario": risk["scenario"],
        "threat_name": risk["threat_name"],
        "baseline_risk": risk["baseline_risk"],
        "proposed_control_ids": "; ".join(controls),
        "unverified_control_ids": "; ".join(not_found),
        "implementation_status": "Not Implemented / Proposed Only",
        "assessment_note": (
            "Controls are catalog-verified proposals. "
            "Implementation and effectiveness have not been verified."
        )
    })


fieldnames = [
    "threat_id",
    "scenario",
    "threat_name",
    "baseline_risk",
    "proposed_control_ids",
    "unverified_control_ids",
    "implementation_status",
    "assessment_note",
]

with OUTPUT_FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(output_rows)


print("=" * 60)
print("HOAN THANH CHUAN BI KIEM SOAT IMPROVED")
print(f"Tong so gia thuyet: {len(output_rows)}")
print(f"So anh xa kiem soat: {len(mappings)}")
print(f"So anh xa khong tim thay: {sum(len(v) for v in unverified_controls.values())}")
print(f"File ket qua: {OUTPUT_FILE}")
print("=" * 60)

print("\nDANH SACH KIEM SOAT THEO GIA THUYET:")

for row in output_rows:
    print(
        f"{row['threat_id']}: "
        f"{row['proposed_control_ids'] or '(khong co)'}"
    )

    if row["unverified_control_ids"]:
        print(
            "  CHUA XAC MINH:",
            row["unverified_control_ids"]
        )
