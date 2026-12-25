
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SOURCE = (
    ROOT
    / "oscal-content-main"
    / "nist.gov"
    / "SP800-53"
    / "rev5"
    / "json"
    / "NIST_SP-800-53_rev5_PRIVACY-baseline-resolved-profile_catalog.json"
)

OUTPUT = ROOT / "data" / "nist_privacy_controls.csv"


def get_text(parts):
    texts = []

    for part in parts:
        if not isinstance(part, dict):
            continue

        if part.get("prose"):
            texts.append(part["prose"])

        texts.extend(get_text(part.get("parts", [])))

    return " ".join(texts).strip()


def extract_controls(items, parent_id=""):
    result = []

    for control in items:
        control_id = control.get("id", "")
        title = control.get("title", "")

        description = get_text(control.get("parts", []))

        result.append({
            "control_id": control_id,
            "title": title,
            "description": description,
            "parent_control_id": parent_id,
            "control_type": (
                "Enhancement" if parent_id else "Main Control"
            )
        })

        result.extend(
            extract_controls(
                control.get("controls", []),
                control_id
            )
        )

    return result


def process_groups(groups):
    result = []

    for group in groups:
        result.extend(
            extract_controls(group.get("controls", []))
        )

        result.extend(
            process_groups(group.get("groups", []))
        )

    return result


if not SOURCE.exists():
    raise FileNotFoundError(
        f"Khong tim thay file OSCAL: {SOURCE}"
    )

with SOURCE.open("r", encoding="utf-8") as f:
    data = json.load(f)

catalog = data.get("catalog")

if not isinstance(catalog, dict):
    raise ValueError("File khong chua OSCAL catalog.")

controls = extract_controls(catalog.get("controls", []))
controls.extend(process_groups(catalog.get("groups", [])))

ids = [item["control_id"] for item in controls]

if len(ids) != len(set(ids)):
    raise ValueError("Co control ID trung lap.")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "control_id",
            "title",
            "description",
            "parent_control_id",
            "control_type"
        ]
    )

    writer.writeheader()
    writer.writerows(controls)

main_count = sum(
    item["control_type"] == "Main Control"
    for item in controls
)

enhancement_count = sum(
    item["control_type"] == "Enhancement"
    for item in controls
)

print("===== NIST OSCAL PRIVACY CONTROLS =====")
print("Main controls:", main_count)
print("Enhancements:", enhancement_count)
print("Total records:", len(controls))
print("Unique IDs:", len(set(ids)))
print("Saved:", OUTPUT)
