import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RISK_FILE = ROOT / "data" / "privacy_risk_assessment_updated.csv"
MAPPING_FILE = ROOT / "data" / "linddun_oscal_mapping_final.csv"
PROPOSED_FILE = ROOT / "data" / "improved_controls_proposed.csv"

EXPECTED_THREATS = 25
EXPECTED_MAPPINGS = 79
ELIGIBLE_CLASSES = {"Direct Mitigation", "Supporting Control"}


def read_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames or [], list(reader)


risk_columns, risks = read_csv(RISK_FILE)
mapping_columns, mappings = read_csv(MAPPING_FILE)
proposed_columns, proposed = read_csv(PROPOSED_FILE)

print("=" * 64)
print("IMPROVED RISK INPUT VALIDATION")
print("=" * 64)

required_mapping_columns = {
    "threat_id", "control_id", "catalog_status",
    "review_status", "mitigation_class", "implementation_status"
}
required_proposed_columns = {
    "threat_id", "proposed_control_ids",
    "excluded_control_ids", "implementation_status"
}

if not required_mapping_columns.issubset(mapping_columns):
    raise ValueError(
        "Mapping columns missing: "
        + str(sorted(required_mapping_columns - set(mapping_columns)))
    )

if not required_proposed_columns.issubset(proposed_columns):
    raise ValueError(
        "Proposed-control columns missing: "
        + str(sorted(required_proposed_columns - set(proposed_columns)))
    )

risk_ids = [r["threat_id"].strip() for r in risks]
mapping_threat_ids = {r["threat_id"].strip() for r in mappings}
proposed_ids = [r["threat_id"].strip() for r in proposed]

if len(risks) != EXPECTED_THREATS:
    raise ValueError(f"Expected 25 risk records; found {len(risks)}")

if len(set(risk_ids)) != EXPECTED_THREATS:
    raise ValueError("Risk file has missing or duplicate threat IDs")

if len(mappings) != EXPECTED_MAPPINGS:
    raise ValueError(f"Expected 79 mapping rows; found {len(mappings)}")

if len(proposed) != EXPECTED_THREATS:
    raise ValueError(f"Expected 25 proposed-control rows; found {len(proposed)}")

if set(proposed_ids) != set(risk_ids):
    raise ValueError("Threat IDs in risk and proposed-control files differ")

if not mapping_threat_ids.issubset(set(risk_ids)):
    raise ValueError("Mapping file contains unknown threat IDs")

mapping_pairs = [
    (r["threat_id"].strip(), r["control_id"].strip())
    for r in mappings
]

if len(mapping_pairs) != len(set(mapping_pairs)):
    raise ValueError("Duplicate threat-control mapping pairs detected")

eligible_pairs = set()
excluded_pairs = set()

for row in mappings:
    threat_id = row["threat_id"].strip()
    control_id = row["control_id"].strip()
    catalog_status = row["catalog_status"].strip()
    review_status = row["review_status"].strip()
    mitigation_class = row["mitigation_class"].strip()
    implementation_status = row["implementation_status"].strip()

    if implementation_status != "Not Verified":
        raise ValueError(
            f"{threat_id}/{control_id}: unexpected implementation status "
            f"{implementation_status!r}"
        )

    eligible = (
        catalog_status in {"Privacy Baseline", "Full Catalog Only"}
        and review_status == "Assessed"
        and mitigation_class in ELIGIBLE_CLASSES
    )

    pair = (threat_id, control_id)

    if eligible:
        eligible_pairs.add(pair)
    else:
        excluded_pairs.add(pair)

actual_proposed_pairs = set()
actual_excluded_pairs = set()

for row in proposed:
    threat_id = row["threat_id"].strip()

    if row["implementation_status"].strip() != "Not Verified":
        raise ValueError(
            f"{threat_id}: proposed implementation must remain Not Verified"
        )

    for control_id in row["proposed_control_ids"].split(";"):
        control_id = control_id.strip()
        if control_id:
            actual_proposed_pairs.add((threat_id, control_id))

    for control_id in row["excluded_control_ids"].split(";"):
        control_id = control_id.strip()
        if control_id:
            actual_excluded_pairs.add((threat_id, control_id))

if actual_proposed_pairs != eligible_pairs:
    missing = sorted(eligible_pairs - actual_proposed_pairs)
    extra = sorted(actual_proposed_pairs - eligible_pairs)
    raise ValueError(
        f"Proposed pairs mismatch. Missing={missing}; Extra={extra}"
    )

if actual_excluded_pairs != excluded_pairs:
    missing = sorted(excluded_pairs - actual_excluded_pairs)
    extra = sorted(actual_excluded_pairs - excluded_pairs)
    raise ValueError(
        f"Excluded pairs mismatch. Missing={missing}; Extra={extra}"
    )

if eligible_pairs & actual_excluded_pairs:
    raise ValueError("A pair is both proposed and excluded")

print(f"[PASS] Risk records: {len(risks)}")
print(f"[PASS] Official mapping rows: {len(mappings)}")
print(f"[PASS] Proposed threat records: {len(proposed)}")
print(f"[PASS] Unique mapping pairs: {len(mapping_pairs)}")
print(f"[PASS] Eligible proposed pairs: {len(actual_proposed_pairs)}")
print(f"[PASS] Excluded pairs retained: {len(actual_excluded_pairs)}")
print("[PASS] All implementation statuses remain Not Verified")
print("[PASS] Proposed and excluded pairs match official mapping")
print("=" * 64)
print("IMPROVED INPUT VALIDATION: PASS")
