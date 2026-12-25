
import csv
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

INPUT = (
    ROOT / "results" / "usability"
    / "internal_usability_checklist.csv"
)

OUTPUT_DIR = ROOT / "results" / "usability"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

VALID_RESULTS = {
    "PASS", "FAIL", "NOT_VERIFIED"
}

EXPECTED_GUIDES = {
    f"G{i:02d}" for i in range(1, 10)
}

EXPECTED_CRITERIA = {
    f"C{i:02d}" for i in range(1, 6)
}

with INPUT.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    reader = csv.DictReader(f)
    rows = list(reader)

issues = []
seen = set()

for index, row in enumerate(rows, start=1):
    guide = row["guide_id"].strip()
    criterion = row["criterion_id"].strip()
    result = row["result"].strip()
    evidence = row["evidence_or_reason"].strip()

    key = (guide, criterion)

    if key in seen:
        issues.append({
            "row": index,
            "issue": "Duplicate guide-criterion pair",
            "detail": f"{guide}-{criterion}"
        })

    seen.add(key)

    if guide not in EXPECTED_GUIDES:
        issues.append({
            "row": index,
            "issue": "Unexpected guide ID",
            "detail": guide
        })

    if criterion not in EXPECTED_CRITERIA:
        issues.append({
            "row": index,
            "issue": "Unexpected criterion ID",
            "detail": criterion
        })

    if result not in VALID_RESULTS:
        issues.append({
            "row": index,
            "issue": "Invalid or missing result",
            "detail": result
        })

    if len(evidence) < 20:
        issues.append({
            "row": index,
            "issue": "Evidence missing or too short",
            "detail": f"{guide}-{criterion}: {evidence}"
        })

expected_pairs = {
    (guide, criterion)
    for guide in EXPECTED_GUIDES
    for criterion in EXPECTED_CRITERIA
}

for guide, criterion in sorted(expected_pairs - seen):
    issues.append({
        "row": "",
        "issue": "Missing guide-criterion pair",
        "detail": f"{guide}-{criterion}"
    })

counts = Counter(
    row["result"].strip()
    for row in rows
)

summary = {
    "evaluation_type": "Internal usability review",
    "total_rows": len(rows),
    "expected_rows": 45,
    "pass": counts["PASS"],
    "fail": counts["FAIL"],
    "not_verified": counts["NOT_VERIFIED"],
    "validation_issues": len(issues),
    "validation_status": (
        "PASS"
        if len(rows) == 45 and not issues
        else "NEEDS_REVIEW"
    ),
    "interpretation": (
        "Internal reviewer assessment only. "
        "No participant usability testing performed."
    ),
    "limitations": [
        "PASS represents an internal criterion judgment.",
        "NOT_VERIFIED is not counted as PASS.",
        "Evidence length does not prove evidence accuracy.",
        "This check does not validate real-world effectiveness."
    ]
}

summary_file = (
    OUTPUT_DIR / "internal_usability_validation.json"
)

issues_file = (
    OUTPUT_DIR / "internal_usability_issues.csv"
)

with summary_file.open(
    "w", encoding="utf-8"
) as f:
    json.dump(
        summary,
        f,
        indent=2,
        ensure_ascii=False
    )

with issues_file.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["row", "issue", "detail"]
    )
    writer.writeheader()
    writer.writerows(issues)

print("=" * 60)
print("INTERNAL USABILITY VALIDATION")
print("=" * 60)
print(f"Total rows: {len(rows)}/45")
print(f"PASS: {counts['PASS']}")
print(f"FAIL: {counts['FAIL']}")
print(f"NOT_VERIFIED: {counts['NOT_VERIFIED']}")
print(f"Validation issues: {len(issues)}")
print(f"Status: {summary['validation_status']}")

if issues:
    print("\nIssues found:")
    for issue in issues[:10]:
        print(
            f"  {issue['issue']}: {issue['detail']}"
        )

print(f"\nSummary: {summary_file}")
print(f"Issues: {issues_file}")
print("=" * 60)
