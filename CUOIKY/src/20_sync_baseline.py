
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

BASELINE = ROOT / "results" / "baseline_assessment_final.csv"
ASSESSMENT = ROOT / "data" / "privacy_risk_assessment.csv"
OUTPUT = ROOT / "data" / "privacy_risk_assessment_updated.csv"

FIELDS = [
    "baseline_likelihood",
    "baseline_impact",
    "baseline_risk",
    "baseline_rationale",
]


def load_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Khong tim thay file: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


baseline_columns, baseline_rows = load_csv(BASELINE)
assessment_columns, assessment_rows = load_csv(ASSESSMENT)

required = {"threat_id", *FIELDS}

for columns in [baseline_columns, assessment_columns]:
    if not columns or not required.issubset(columns):
        raise ValueError("File CSV thieu cot can thiet")


def make_index(rows):
    result = {}
    for row in rows:
        key = row["threat_id"].strip()
        if not key or key in result:
            raise ValueError(f"threat_id rong hoac trung: {key}")
        result[key] = row
    return result


baseline_by_id = make_index(baseline_rows)
assessment_by_id = make_index(assessment_rows)

expected = {f"T{i:03d}" for i in range(1, 26)}

if set(baseline_by_id) != expected:
    raise ValueError("Baseline khong du T001-T025")

if set(assessment_by_id) != expected:
    raise ValueError("Assessment khong du T001-T025")

for threat_id, row in assessment_by_id.items():
    source = baseline_by_id[threat_id]

    # Kiem tra thong tin gia thuyet truoc khi dong bo
    for field in ["scenario", "flow_id", "threat_name"]:
        if field in source and field in row:
            if source[field].strip() != row[field].strip():
                raise ValueError(
                    f"{threat_id}: khong khop cot {field}"
                )

    likelihood = int(source["baseline_likelihood"])
    impact = int(source["baseline_impact"])
    risk = int(source["baseline_risk"])

    if not (1 <= likelihood <= 5 and 1 <= impact <= 5):
        raise ValueError(f"{threat_id}: diem ngoai khoang 1-5")

    if risk != likelihood * impact:
        raise ValueError(f"{threat_id}: sai phep tinh risk")

    if not source["baseline_rationale"].strip():
        raise ValueError(f"{threat_id}: thieu rationale")

    for field in FIELDS:
        row[field] = source[field]

    row["assessment_status"] = "Baseline Assessed"

# Tao file moi, khong ghi de du lieu goc
with OUTPUT.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=assessment_columns)
    writer.writeheader()
    writer.writerows(assessment_rows)

print("=" * 55)
print("DONG BO BASELINE THANH CONG")
print(f"Tong so gia thuyet: {len(assessment_rows)}")
print("Da dong bo: 25/25")
print(f"File ket qua: {OUTPUT}")
print("=" * 55)
