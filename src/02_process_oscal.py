
import json
import csv
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    ROOT / "oscal-content-main"
    / "nist.gov" / "SP800-53" / "rev5" / "json"
    / "NIST_SP-800-53_rev5_catalog.json"
)

OUTPUT_DIR = ROOT / "data"
OUTPUT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "oscal_controls_clean.csv"



def extract_text(parts):
    if isinstance(parts, str):
        return parts

    if not isinstance(parts, list):
        return ""

    texts = []

    for part in parts:
        if not isinstance(part, dict):
            continue

        prose = part.get("prose")

        if isinstance(prose, str) and prose.strip():
            texts.append(prose.strip())

        nested_text = extract_text(part.get("parts", []))

        if nested_text:
            texts.append(nested_text)

    return " ".join(texts)



def extract_controls(controls, family, parent_id=""):
    rows = []

    for control in controls:
        control_id = control.get("id", "")
        title = control.get("title", "")

        description = extract_text(control.get("parts", []))

        rows.append({
            "control_id": control_id,
            "title": title,
            "family": family,
            "parent_id": parent_id,
            "description": description,
            "is_enhancement": bool(parent_id)
        })

        rows.extend(
            extract_controls(
                control.get("controls", []),
                family,
                control_id
            )
        )

    return rows


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(INPUT_FILE)

    with INPUT_FILE.open("r", encoding="utf-8") as f:
        document = json.load(f)

    catalog = document["catalog"]
    rows = []

    rows.extend(
        extract_controls(
            catalog.get("controls", []),
            "Ungrouped"
        )
    )

    def process_groups(groups):
        result = []

        for group in groups:
            family = group.get("id", "Unknown")

            result.extend(
                extract_controls(
                    group.get("controls", []),
                    family
                )
            )

            result.extend(
                process_groups(group.get("groups", []))
            )

        return result

    rows.extend(process_groups(catalog.get("groups", [])))

    ids = [r["control_id"] for r in rows]
    counts = Counter(ids)

    duplicate_ids = [
        control_id
        for control_id, count in counts.items()
        if count > 1
    ]

    missing_ids = sum(not r["control_id"] for r in rows)
    missing_titles = sum(not r["title"] for r in rows)

    fields = [
        "control_id",
        "title",
        "family",
        "parent_id",
        "description",
        "is_enhancement"
    ]

    with OUTPUT_FILE.open(
        "w", newline="", encoding="utf-8-sig"
    ) as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print("===== KET QUA XU LY OSCAL =====")
    print("Tong so ban ghi:", len(rows))
    print(
        "Control cap chinh:",
        sum(not r["is_enhancement"] for r in rows)
    )
    print(
        "Control enhancement:",
        sum(r["is_enhancement"] for r in rows)
    )
    print("So ID trung lap:", len(duplicate_ids))
    print("So ID bi thieu:", missing_ids)
    print("So tieu de bi thieu:", missing_titles)
    print("Da luu file:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
