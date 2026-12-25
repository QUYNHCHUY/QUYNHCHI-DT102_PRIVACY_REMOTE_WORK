
import csv
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

MAPPING_FILE = ROOT / "data" / "linddun_oscal_mapping.csv"

FULL_CATALOG_FILE = (
    ROOT / "oscal-content-main"
    / "nist.gov"
    / "SP800-53"
    / "rev5"
    / "json"
    / "NIST_SP-800-53_rev5_catalog.json"
)

OUTPUT_FILE = ROOT / "data" / "linddun_oscal_mapping_verified.csv"


def collect_controls(catalog):
    result = {}

    def visit_controls(controls):
        for control in controls:
            control_id = control.get("id", "").lower()

            if control_id:
                result[control_id] = {
                    "title": control.get("title", ""),
                    "control_id": control_id
                }

            visit_controls(control.get("controls", []))

    def visit_groups(groups):
        for group in groups:
            visit_controls(group.get("controls", []))
            visit_groups(group.get("groups", []))

    visit_controls(catalog.get("controls", []))
    visit_groups(catalog.get("groups", []))

    return result


with FULL_CATALOG_FILE.open("r", encoding="utf-8") as f:
    data = json.load(f)

catalog = data.get("catalog")

if not isinstance(catalog, dict):
    raise ValueError("Invalid OSCAL catalog.")

full_controls = collect_controls(catalog)

with MAPPING_FILE.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    reader = csv.DictReader(f)
    mappings = list(reader)
    original_fields = list(reader.fieldnames or [])

required = {
    "threat_id",
    "control_id",
    "in_privacy_baseline"
}

if not required.issubset(original_fields):
    raise ValueError("Mapping CSV thieu cot bat buoc.")

output_rows = []

for row in mappings:
    control_id = row["control_id"].strip().lower()
    full_match = full_controls.get(control_id)

    if row["in_privacy_baseline"] == "Yes":
        status = "Privacy Baseline"
    elif full_match:
        status = "Full Catalog Only"
    else:
        status = "Not Found"

    updated = dict(row)

    updated["in_full_catalog"] = (
        "Yes" if full_match else "No"
    )

    updated["full_catalog_title"] = (
        full_match["title"] if full_match else ""
    )

    updated["catalog_status"] = status

    output_rows.append(updated)

extra_fields = [
    "in_full_catalog",
    "full_catalog_title",
    "catalog_status"
]

with OUTPUT_FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f,
        fieldnames=original_fields + extra_fields
    )
    writer.writeheader()
    writer.writerows(output_rows)

counts = Counter(
    row["catalog_status"] for row in output_rows
)

print("===== VERIFY NIST OSCAL MAPPING =====")
print("Full catalog controls:", len(full_controls))
print("Mapping rows:", len(output_rows))
print("Privacy Baseline:", counts["Privacy Baseline"])
print("Full Catalog Only:", counts["Full Catalog Only"])
print("Not Found:", counts["Not Found"])
print("Saved:", OUTPUT_FILE)
