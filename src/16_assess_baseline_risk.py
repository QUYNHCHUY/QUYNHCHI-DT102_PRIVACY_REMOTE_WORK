
import csv
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = ROOT / "data" / "privacy_risk_assessment.csv"
CONFIG_FILE = ROOT / "configs" / "risk_scoring.json"
OUTPUT_FILE = ROOT / "results" / "baseline_assessment_template.csv"

with CONFIG_FILE.open("r", encoding="utf-8") as f:
    config = json.load(f)

with INPUT_FILE.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    reader = csv.DictReader(f)
    rows = list(reader)

required_columns = {
    "threat_id",
    "scenario",
    "flow_id",
    "linddun_category",
    "threat_name",
    "threat_description",
    "baseline_likelihood",
    "baseline_impact",
    "baseline_risk",
    "baseline_rationale"
}

if not rows:
    raise ValueError("Risk assessment file is empty.")

missing = required_columns - set(rows[0].keys())

if missing:
    raise ValueError(f"Missing columns: {missing}")

output_fields = [
    "threat_id",
    "scenario",
    "flow_id",
    "linddun_category",
    "threat_name",
    "threat_description",
    "baseline_likelihood",
    "baseline_impact",
    "baseline_risk",
    "baseline_rationale"
]

output_rows = []

for row in rows:
    output_rows.append({
        field: row.get(field, "")
        for field in output_fields
    })

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT_FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(f, fieldnames=output_fields)
    writer.writeheader()
    writer.writerows(output_rows)

counts = Counter(row["scenario"] for row in rows)

print("===== DT102 BASELINE RISK ASSESSMENT =====")
print("Total threats:", len(rows))

for scenario, count in sorted(counts.items()):
    print(f"{scenario}: {count}")

print("Risk formula:", config["risk_formula"])
print("Status: Ready for manual assessment")
print("Saved:", OUTPUT_FILE)
