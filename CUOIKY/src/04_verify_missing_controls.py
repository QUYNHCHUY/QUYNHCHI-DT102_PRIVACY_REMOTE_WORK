
import csv
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

SOURCE = (
    ROOT / "oscal-content-main"
    / "nist.gov" / "SP800-53" / "rev5" / "json"
    / "NIST_SP-800-53_rev5_catalog.json"
)

MISSING_CSV = ROOT / "results" / "missing_descriptions.csv"
OUTPUT_CSV = ROOT / "results" / "missing_controls_verified.csv"

with SOURCE.open("r", encoding="utf-8") as f:
    catalog = json.load(f)["catalog"]

with MISSING_CSV.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    missing_rows = list(csv.DictReader(f))


def collect_controls(groups):
    controls = {}

    def walk_control(control):
        control_id = control.get("id", "")
        controls[control_id] = control

        for child in control.get("controls", []):
            walk_control(child)

    def walk_group(group):
        for control in group.get("controls", []):
            walk_control(control)

        for child in group.get("groups", []):
            walk_group(child)

    for control in catalog.get("controls", []):
        walk_control(control)

    for group in groups:
        walk_group(group)

    return controls


def count_prose(parts):
    count = 0

    for part in parts:
        if not isinstance(part, dict):
            continue

        prose = part.get("prose", "")

        if isinstance(prose, str) and prose.strip():
            count += 1

        count += count_prose(part.get("parts", []))

    return count


controls = collect_controls(catalog.get("groups", []))
results = []

for row in missing_rows:
    control_id = row["control_id"]
    original = controls.get(control_id)

    if original is None:
        status = "NOT_FOUND"
        prose_count = 0
    else:
        prose_count = count_prose(original.get("parts", []))

        if prose_count == 0:
            status = "NO_PROSE_IN_SOURCE"
        else:
            status = "PARSER_NEEDS_REVIEW"

    results.append({
        "control_id": control_id,
        "title": row["title"],
        "family": row["family"],
        "parent_id": row["parent_id"],
        "source_prose_count": prose_count,
        "verification_status": status
    })

with OUTPUT_CSV.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f, fieldnames=list(results[0].keys())
    )
    writer.writeheader()
    writer.writerows(results)

summary = Counter(
    row["verification_status"] for row in results
)

print("===== VERIFY MISSING CONTROLS =====")
print("So ban ghi kiem tra:", len(results))

for status, count in sorted(summary.items()):
    print(status, ":", count)

print("Da luu:", OUTPUT_CSV)
