
import csv
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

RISK_FILE = ROOT / "data" / "privacy_risk_assessment_updated.csv"
CONTROLS_FILE = ROOT / "data" / "improved_controls_reviewed.csv"

OUTPUT_FILE = ROOT / "results" / "privacy_risk_comparison.csv"


def read_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Khong tim thay file: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def risk_level(score):
    if score <= 4:
        return "Low"
    if score <= 9:
        return "Medium"
    if score <= 16:
        return "High"
    return "Very High"


risks = read_csv(RISK_FILE)
controls = read_csv(CONTROLS_FILE)

controls_by_id = {
    row["threat_id"].strip(): row
    for row in controls
}

expected = {f"T{i:03d}" for i in range(1, 26)}

if {r["threat_id"].strip() for r in risks} != expected:
    raise ValueError("Bang risk khong du T001-T025")

if set(controls_by_id) != expected or len(controls) != 25:
    raise ValueError("Bang controls khong du 25 gia thuyet")

output = []

for row in risks:
    threat_id = row["threat_id"].strip()
    control = controls_by_id[threat_id]

    baseline_l = int(row["baseline_likelihood"])
    baseline_i = int(row["baseline_impact"])
    baseline_risk = int(row["baseline_risk"])

    if not (1 <= baseline_l <= 5 and 1 <= baseline_i <= 5):
        raise ValueError(f"{threat_id}: diem Baseline khong hop le")

    if baseline_risk != baseline_l * baseline_i:
        raise ValueError(f"{threat_id}: sai phep tinh Baseline")

    proposed_ids = control["proposed_control_ids"].strip()
    unverified_ids = control["unverified_control_ids"].strip()

    # KICH BAN GIA DINH:
    # Neu co bien phap de xuat va gia dinh trien khai hieu qua,
    # likelihood giam 1 muc, impact giu nguyen.
    #
    # KHONG SU DUNG diem nay lam bang chung hieu qua thuc te.
    if proposed_ids:
        improved_l = max(1, baseline_l - 1)
        improved_i = baseline_i
        assumption = (
            "Scenario assumption: proposed catalog-verified "
            "controls are implemented effectively, reducing "
            "likelihood by one point. Impact is unchanged. "
            "Implementation and effectiveness are not verified."
        )
    else:
        improved_l = baseline_l
        improved_i = baseline_i
        assumption = (
            "No catalog-verified proposed control available. "
            "No risk reduction assumed."
        )

    residual = improved_l * improved_i

    output.append({
        "threat_id": threat_id,
        "scenario": row["scenario"],
        "threat_name": row["threat_name"],
        "baseline_likelihood": baseline_l,
        "baseline_impact": baseline_i,
        "baseline_risk": baseline_risk,
        "baseline_level": risk_level(baseline_risk),
        "proposed_control_ids": proposed_ids,
        "unverified_control_ids": unverified_ids,
        "improved_likelihood": improved_l,
        "improved_impact": improved_i,
        "residual_risk": residual,
        "residual_level": risk_level(residual),
        "risk_reduction": baseline_risk - residual,
        "improvement_assumption": assumption,
        "implementation_status": "Not Verified",
        "assessment_type": "Hypothetical Scenario"
    })


fieldnames = list(output[0].keys())

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT_FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(output)


baseline_total = sum(r["baseline_risk"] for r in output)
residual_total = sum(r["residual_risk"] for r in output)

print("=" * 60)
print("HOAN THANH DANH GIA IMPROVED / RESIDUAL RISK")
print("=" * 60)

print(f"So gia thuyet: {len(output)}")
print(f"Tong diem Baseline: {baseline_total}")
print(f"Tong diem Residual: {residual_total}")
print(f"Muc giam diem gia dinh: {baseline_total - residual_total}")

print("\nPHAN BO MUC RUI RO:")

for label, field in [
    ("Baseline", "baseline_level"),
    ("Residual", "residual_level")
]:
    counts = Counter(r[field] for r in output)
    print(f"\n{label}:")
    for level in ["Low", "Medium", "High", "Very High"]:
        print(f"  {level}: {counts.get(level, 0)}")

print(f"\nFile ket qua: {OUTPUT_FILE}")
print("=" * 60)

