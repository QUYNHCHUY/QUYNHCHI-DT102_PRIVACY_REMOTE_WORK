
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

THREAT_FILE = (
    ROOT / "data" / "linddun_threat_register_expanded.csv"
)

CONFIG_FILE = ROOT / "configs" / "risk_scoring.json"

OUTPUT_FILE = ROOT / "data" / "privacy_risk_assessment.csv"

# 1. Doc cau hinh danh gia rui ro
with CONFIG_FILE.open("r", encoding="utf-8-sig") as f:
    config = json.load(f)

if config.get("score_formula") != "likelihood * impact":
    raise ValueError("Cong thuc tinh risk khong hop le.")

# 2. Doc 25 gia thuyet LINDDUN
with THREAT_FILE.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    reader = csv.DictReader(f)
    threats = list(reader)

required = {
    "threat_id",
    "scenario",
    "flow_id",
    "linddun_category",
    "threat_name",
    "threat_description"
}

missing = required - set(reader.fieldnames or [])

if missing:
    raise ValueError(f"Thieu cot: {sorted(missing)}")

if not threats:
    raise ValueError("Khong co du lieu threat.")

ids = [row["threat_id"] for row in threats]

if len(ids) != len(set(ids)):
    raise ValueError("Threat ID bi trung lap.")

# 3. Tao bang cham diem, chua gan diem tuy y
rows = []

for threat in threats:
    rows.append({
        "threat_id": threat["threat_id"],
        "scenario": threat["scenario"],
        "flow_id": threat["flow_id"],
        "linddun_category": threat["linddun_category"],
        "threat_name": threat["threat_name"],
        "threat_description": threat["threat_description"],
        "baseline_likelihood": "",
        "baseline_impact": "",
        "baseline_risk": "",
        "baseline_rationale": "",
        "proposed_control_ids": "",
        "improved_likelihood": "",
        "improved_impact": "",
        "residual_risk": "",
        "improved_rationale": "",
        "assessment_status": "Pending"
    })

# 4. Xuat CSV
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT_FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f,
        fieldnames=list(rows[0].keys())
    )
    writer.writeheader()
    writer.writerows(rows)

print("===== PRIVACY RISK ASSESSMENT =====")
print("So gia thuyet:", len(threats))
print("Cong thuc:", config["score_formula"])
print("Trang thai: Pending")
print("Da luu:", OUTPUT_FILE)
