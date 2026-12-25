
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CHECKLIST = (
    ROOT / "results" / "usability"
    / "internal_usability_checklist.csv"
)

GUIDANCE = ROOT / "data" / "privacy_user_guidance.csv"

with GUIDANCE.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    guides = {
        row["guide_id"]: row
        for row in csv.DictReader(f)
    }

with CHECKLIST.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    rows = list(reader)

def save():
    with CHECKLIST.open(
        "w", encoding="utf-8-sig", newline=""
    ) as f:
        writer = csv.DictWriter(
            f, fieldnames=fields
        )
        writer.writeheader()
        writer.writerows(rows)

print("=" * 65)
print("INTERNAL USABILITY REVIEW")
print("=" * 65)
print("P = PASS")
print("F = FAIL")
print("N = NOT VERIFIED")
print("Q = SAVE AND QUIT")
print("=" * 65)

reviewer = input(
    "Reviewer code (example: R01): "
).strip()

if not reviewer:
    reviewer = "R01"

total = len(rows)

for index, row in enumerate(rows, start=1):

    if row["result"].strip():
        continue

    guide = guides[row["guide_id"]]

    print("\n" + "-" * 65)
    print(f"Progress: {index}/{total}")
    print(f"Guide: {row['guide_id']}")
    print(f"Scenario: {row['scenario']}")
    print(f"Title: {row['guide_title']}")
    print(f"Instruction: {guide['instruction']}")
    print(f"Expected action: {guide['expected_action']}")
    print()
    print(f"Criterion: {row['criterion_id']}")
    print(f"Question: {row['evaluation_question']}")

    while True:
        answer = input(
            "\nResult [P/F/N/Q]: "
        ).strip().upper()

        if answer in ["P", "F", "N", "Q"]:
            break

        print("Please enter P, F, N, or Q.")

    if answer == "Q":
        save()
        print("\nProgress saved. Exiting.")
        break

    evidence = ""

    while not evidence:
        evidence = input(
            "Evidence or reason: "
        ).strip()

        if not evidence:
            print(
                "Evidence or reason cannot be empty."
            )

    result_map = {
        "P": "PASS",
        "F": "FAIL",
        "N": "NOT_VERIFIED",
    }

    row["result"] = result_map[answer]
    row["evidence_or_reason"] = evidence
    row["reviewer"] = reviewer

    save()

    print("Saved successfully.")

completed = sum(
    bool(row["result"].strip())
    for row in rows
)

print("\n" + "=" * 65)
print("REVIEW PROGRESS")
print("=" * 65)
print(f"Reviewed: {completed}/{total}")
print(f"Remaining: {total - completed}")
print(f"File: {CHECKLIST}")
print("=" * 65)
