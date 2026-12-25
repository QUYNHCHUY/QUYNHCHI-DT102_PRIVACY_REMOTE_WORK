
import csv
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

THREAT_FILE = (
    ROOT / "data" / "linddun_threat_register_expanded.csv"
)

CONTROL_FILE = ROOT / "data" / "nist_privacy_controls.csv"

OUTPUT_FILE = (
    ROOT / "data" / "linddun_oscal_mapping.csv"
)

# Danh sach control de xuat can kiem tra
# Day la ung vien anh xa, khong phai ket luan hieu qua.

CANDIDATES = {
    "Linking": [
        "ac-4", "au-3", "si-12"
    ],
    "Identifying": [
        "ac-3", "ia-2", "si-12"
    ],
    "Non-repudiation": [
        "au-2", "au-6", "au-11"
    ],
    "Detecting": [
        "au-12", "ac-6", "si-12"
    ],
    "Disclosure": [
        "ac-3", "ac-4", "sc-8", "sc-28"
    ],
    "Unawareness": [
        "pt-5", "pt-6", "tr-1"
    ],
    "Non-compliance": [
        "pt-2", "pt-3", "si-12"
    ]
}


def read_csv(path):
    with path.open(
        "r", encoding="utf-8-sig", newline=""
    ) as f:
        reader = csv.DictReader(f)
        return list(reader), set(reader.fieldnames or [])


threats, threat_fields = read_csv(THREAT_FILE)
controls, control_fields = read_csv(CONTROL_FILE)

required_threat_fields = {
    "threat_id", "scenario",
    "flow_id", "linddun_category"
}

required_control_fields = {
    "control_id", "title"
}

if not required_threat_fields <= threat_fields:
    raise ValueError("Threat CSV thieu cot bat buoc.")

if not required_control_fields <= control_fields:
    raise ValueError("Control CSV thieu cot bat buoc.")

control_lookup = {
    row["control_id"].strip().lower(): row
    for row in controls
}

rows = []

for threat in threats:
    category = threat["linddun_category"].strip()

    if category not in CANDIDATES:
        raise ValueError(
            f"Unknown LINDDUN category: {category}"
        )

    for control_id in CANDIDATES[category]:
        matched = control_lookup.get(control_id)

        rows.append({
            "threat_id": threat["threat_id"],
            "scenario": threat["scenario"],
            "flow_id": threat["flow_id"],
            "linddun_category": category,
            "control_id": control_id,
            "control_title": (
                matched["title"] if matched else ""
            ),
            "in_privacy_baseline": (
                "Yes" if matched else "No"
            ),
            "mapping_status": (
                "Needs Review" if matched
                else "Not In Extracted Baseline"
            ),
            "mapping_rationale": "",
            "implementation_status": "Not Verified"
        })

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

fieldnames = [
    "threat_id",
    "scenario",
    "flow_id",
    "linddun_category",
    "control_id",
    "control_title",
    "in_privacy_baseline",
    "mapping_status",
    "mapping_rationale",
    "implementation_status"
]

with OUTPUT_FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f, fieldnames=fieldnames
    )
    writer.writeheader()
    writer.writerows(rows)

status_counts = Counter(
    row["mapping_status"] for row in rows
)

mapped_threats = {
    row["threat_id"]
    for row in rows
    if row["in_privacy_baseline"] == "Yes"
}

print("===== LINDDUN - NIST OSCAL MAPPING =====")
print("Threats:", len(threats))
print("Available privacy controls:", len(controls))
print("Candidate mapping rows:", len(rows))
print("Found in baseline:", status_counts["Needs Review"])
print(
    "Not in extracted baseline:",
    status_counts["Not In Extracted Baseline"]
)
print(
    "Threats with at least one baseline candidate:",
    len(mapped_threats)
)
print("Saved:", OUTPUT_FILE)
