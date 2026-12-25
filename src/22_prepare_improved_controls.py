import csv
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent

RISK_FILE = ROOT / "data" / "privacy_risk_assessment_updated.csv"
MAPPING_FILE = ROOT / "data" / "linddun_oscal_mapping_final.csv"
OUTPUT_FILE = ROOT / "data" / "improved_controls_proposed.csv"

ELIGIBLE_CLASSES = {
    "Direct Mitigation",
    "Supporting Control",
}

EXPECTED_THREATS = 25


def read_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Khong tim thay: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


risks = read_csv(RISK_FILE)
mappings = read_csv(MAPPING_FILE)

if len(risks) != EXPECTED_THREATS:
    raise ValueError(
        f"Expected {EXPECTED_THREATS} risk records, got {len(risks)}"
    )

risk_ids = [r["threat_id"].strip() for r in risks]

if len(set(risk_ids)) != len(risk_ids):
    raise ValueError("Duplicate threat IDs in risk assessment")

required_mapping_columns = {
    "threat_id",
    "control_id",
    "catalog_status",
    "review_status",
    "mitigation_class",
    "implementation_status",
}

if not mappings:
    raise ValueError("Mapping file is empty")

missing_columns = required_mapping_columns - set(mappings[0].keys())

if missing_columns:
    raise ValueError(
        f"Missing mapping columns: {sorted(missing_columns)}"
    )

risk_id_set = set(risk_ids)
mapping_pairs = set()
eligible_controls = defaultdict(set)
excluded_controls = defaultdict(set)
unverified_controls = defaultdict(set)

for row in mappings:
    threat_id = row["threat_id"].strip()
    control_id = row["control_id"].strip()
    catalog_status = row["catalog_status"].strip()
    review_status = row["review_status"].strip()
    mitigation_class = row["mitigation_class"].strip()
    implementation_status = row["implementation_status"].strip()

    if not threat_id or not control_id:
        raise ValueError("Mapping contains an empty threat_id/control_id")

    if threat_id not in risk_id_set:
        raise ValueError(
            f"Mapping references unknown threat: {threat_id}"
        )

    pair = (threat_id, control_id)

    if pair in mapping_pairs:
        raise ValueError(f"Duplicate mapping pair: {pair}")

    mapping_pairs.add(pair)

    is_catalogued = catalog_status in {
        "Privacy Baseline",
        "Full Catalog Only",
    }

    is_eligible = (
        is_catalogued
        and review_status == "Assessed"
        and mitigation_class in ELIGIBLE_CLASSES
    )

    if is_eligible:
        eligible_controls[threat_id].add(control_id)
    else:
        excluded_controls[threat_id].add(control_id)

    if catalog_status == "Not Found":
        unverified_controls[threat_id].add(control_id)

    if implementation_status != "Not Verified":
        raise ValueError(
            f"{pair}: expected Not Verified implementation status, "
            f"got {implementation_status!r}"
        )

output_rows = []

for risk in risks:
    threat_id = risk["threat_id"].strip()

    controls = sorted(eligible_controls[threat_id])
    excluded = sorted(excluded_controls[threat_id])
    not_found = sorted(unverified_controls[threat_id])

    output_rows.append({
        "threat_id": threat_id,
        "scenario": risk["scenario"],
        "threat_name": risk["threat_name"],
        "baseline_risk": risk["baseline_risk"],
        "proposed_control_ids": "; ".join(controls),
        "excluded_control_ids": "; ".join(excluded),
        "unverified_control_ids": "; ".join(not_found),
        "implementation_status": "Not Verified",
        "assessment_note": (
            "Proposals include only catalogued controls assessed as "
            "Direct Mitigation or Supporting Control. Excluded controls "
            "are retained for traceability. Implementation and "
            "effectiveness have not been verified."
        ),
    })

fieldnames = [
    "threat_id",
    "scenario",
    "threat_name",
    "baseline_risk",
    "proposed_control_ids",
    "excluded_control_ids",
    "unverified_control_ids",
    "implementation_status",
    "assessment_note",
]

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT_FILE.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(output_rows)

proposed_pairs = {
    (row["threat_id"], control_id)
    for row in output_rows
    for control_id in row["proposed_control_ids"].split("; ")
    if control_id
}

expected_pairs = {
    (row["threat_id"].strip(), row["control_id"].strip())
    for row in mappings
    if row["catalog_status"].strip() in {
        "Privacy Baseline",
        "Full Catalog Only",
    }
    and row["review_status"].strip() == "Assessed"
    and row["mitigation_class"].strip() in ELIGIBLE_CLASSES
}

if proposed_pairs != expected_pairs:
    raise ValueError("Proposed controls do not match eligible mappings")

if len(proposed_pairs) != len(expected_pairs):
    raise ValueError("Unexpected proposed control pair count")

print("=" * 60)
print("IMPROVED CONTROLS - REVIEWED MAPPING")
print("=" * 60)
print("Threat records:", len(output_rows))
print("Official mapping rows:", len(mappings))
print("Eligible proposed pairs:", len(proposed_pairs))
print("Excluded mapping pairs:", sum(len(v) for v in excluded_controls.values()))
print("Not Found control pairs:", sum(len(v) for v in unverified_controls.values()))
print("All implementations remain Not Verified")
print("Output:", OUTPUT_FILE)
print("Validation: PASS")
print("=" * 60)

for row in output_rows:
    print(
        f"{row['threat_id']}: "
        f"{row['proposed_control_ids'] or '(no eligible controls)'}"
    )
