
import csv
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data" / "privacy_user_guidance.csv"
OUTPUT_DIR = ROOT / "results" / "usability"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REQUIRED_COLUMNS = [
    "guide_id",
    "scenario",
    "title",
    "instruction",
    "expected_action",
]

EXPECTED_SCENARIOS = [
    "Video Meeting",
    "BYOD",
    "Cloud Storage",
]

with INPUT.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    columns = reader.fieldnames or []
    rows = list(reader)

missing = set(REQUIRED_COLUMNS) - set(columns)

if missing:
    raise ValueError(f"Missing columns: {sorted(missing)}")

results = []

ids = [r["guide_id"].strip() for r in rows]
id_counts = Counter(ids)

for row in rows:
    guide_id = row["guide_id"].strip()
    scenario = row["scenario"].strip()
    title = row["title"].strip()
    instruction = row["instruction"].strip()
    expected_action = row["expected_action"].strip()

    checks = {
        "unique_id": bool(guide_id)
        and id_counts[guide_id] == 1,
        "valid_scenario": scenario in EXPECTED_SCENARIOS,
        "has_title": bool(title),
        "has_instruction": bool(instruction),
        "has_expected_action": bool(expected_action),
    }

    passed = sum(checks.values())
    total = len(checks)

    results.append({
        "guide_id": guide_id,
        "scenario": scenario,
        **checks,
        "checks_passed": passed,
        "checks_total": total,
        "status": "PASS" if passed == total else "FAIL",
    })

scenario_counts = Counter(
    r["scenario"].strip() for r in rows
)

all_scenarios_present = all(
    scenario_counts[s] > 0
    for s in EXPECTED_SCENARIOS
)

total_checks = sum(r["checks_total"] for r in results)
passed_checks = sum(r["checks_passed"] for r in results)

summary = {
    "evaluation_type": "Internal structural usability checklist",
    "guidance_count": len(rows),
    "scenario_distribution": dict(scenario_counts),
    "all_scenarios_present": all_scenarios_present,
    "total_checks": total_checks,
    "passed_checks": passed_checks,
    "structural_completeness_percent": round(
        passed_checks / total_checks * 100, 2
    ) if total_checks else 0,
    "limitations": [
        "Does not measure user comprehension.",
        "Does not measure task completion time.",
        "Does not measure user satisfaction.",
        "No real participant testing was performed.",
        "Passing checks does not prove usability."
    ],
}

detail_file = OUTPUT_DIR / "guidance_structural_check.csv"
summary_file = OUTPUT_DIR / "guidance_usability_summary.json"

with detail_file.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f, fieldnames=list(results[0].keys())
    )
    writer.writeheader()
    writer.writerows(results)

with summary_file.open("w", encoding="utf-8") as f:
    json.dump(
        summary,
        f,
        indent=2,
        ensure_ascii=False
    )

print("=" * 60)
print("PRIVACY GUIDANCE STRUCTURAL CHECK")
print("=" * 60)

print(f"Guidance items: {len(rows)}")
print(f"Passed checks: {passed_checks}/{total_checks}")
print(
    "Structural completeness:",
    f"{summary['structural_completeness_percent']}%"
)
print(f"All scenarios present: {all_scenarios_present}")

print("\nScenario distribution:")
for scenario in EXPECTED_SCENARIOS:
    print(f"  {scenario}: {scenario_counts[scenario]}")

print(f"\nDetail: {detail_file}")
print(f"Summary: {summary_file}")
print("=" * 60)
