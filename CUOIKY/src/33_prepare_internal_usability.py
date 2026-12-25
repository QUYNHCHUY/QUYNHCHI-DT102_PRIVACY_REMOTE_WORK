
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data" / "privacy_user_guidance.csv"

OUTPUT_DIR = ROOT / "results" / "usability"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT = OUTPUT_DIR / "internal_usability_checklist.csv"

criteria = [
    (
        "C01",
        "Clarity",
        "Is the instruction understandable and specific?"
    ),
    (
        "C02",
        "Feasibility",
        "Can the instruction be performed in a demo environment?"
    ),
    (
        "C03",
        "Privacy protection",
        "Does the instruction avoid unnecessary sensitive data?"
    ),
    (
        "C04",
        "Verifiable outcome",
        "Can the expected action be checked?"
    ),
    (
        "C05",
        "Risk relevance",
        "Does the instruction address a relevant privacy risk?"
    ),
]

with INPUT.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    guidance = list(csv.DictReader(f))

if not guidance:
    raise ValueError("Guidance file is empty.")

fields = [
    "guide_id",
    "scenario",
    "guide_title",
    "criterion_id",
    "criterion_name",
    "evaluation_question",
    "result",
    "evidence_or_reason",
    "reviewer",
]

rows = []

for guide in guidance:
    for criterion_id, name, question in criteria:
        rows.append({
            "guide_id": guide["guide_id"],
            "scenario": guide["scenario"],
            "guide_title": guide["title"],
            "criterion_id": criterion_id,
            "criterion_name": name,
            "evaluation_question": question,
            "result": "",
            "evidence_or_reason": "",
            "reviewer": "",
        })

# Avoid overwriting a completed evaluation.
if OUTPUT.exists():
    raise FileExistsError(
        f"Checklist already exists: {OUTPUT}\n"
        "Rename or back up the existing file before rerunning."
    )

with OUTPUT.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("=" * 60)
print("INTERNAL USABILITY CHECKLIST CREATED")
print("=" * 60)

print(f"Guidance items: {len(guidance)}")
print(f"Criteria per guidance: {len(criteria)}")
print(f"Total evaluation rows: {len(rows)}")
print("Evaluation status: NOT YET ASSESSED")
print(f"\nOutput: {OUTPUT}")

print("=" * 60)
