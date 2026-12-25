
import csv
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

DFD_FILE = ROOT / "data" / "remote_work_data_flows.csv"
THREAT_FILE = ROOT / "data" / "linddun_threat_register_expanded.csv"

OUTPUT_DIR = ROOT / "results" / "quality"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def normalize(value):
    return " ".join((value or "").strip().split()).casefold()


flows = load_csv(DFD_FILE)
threats = load_csv(THREAT_FILE)

required = [
    "flow_id",
    "scenario",
    "source",
    "destination",
    "data_type",
]

for filename, rows in [
    ("DFD", flows),
    ("LINDDUN", threats),
]:
    if not rows:
        raise ValueError(f"{filename} is empty")

    missing = set(required) - set(rows[0])
    if missing:
        raise ValueError(
            f"{filename} missing columns: {sorted(missing)}"
        )

flow_counts = Counter(
    row["flow_id"].strip() for row in flows
)

duplicate_flows = sorted(
    flow_id
    for flow_id, count in flow_counts.items()
    if count > 1
)

flow_by_id = {
    row["flow_id"].strip(): row
    for row in flows
}

results = []

for threat in threats:
    threat_id = threat["threat_id"].strip()
    flow_id = threat["flow_id"].strip()

    reference = flow_by_id.get(flow_id)
    differences = []

    if not reference:
        differences.append("flow_id_not_found")
    else:
        for field in [
            "scenario",
            "source",
            "destination",
            "data_type",
        ]:
            if normalize(threat[field]) != normalize(
                reference[field]
            ):
                differences.append(f"{field}_mismatch")

    if flow_id in duplicate_flows:
        differences.append("duplicate_flow_id_in_dfd")

    results.append({
        "threat_id": threat_id,
        "flow_id": flow_id,
        "scenario": threat["scenario"],
        "source": threat["source"],
        "destination": threat["destination"],
        "data_type": threat["data_type"],
        "status": "PASS" if not differences else "FAIL",
        "issues": "; ".join(differences),
    })


referenced_ids = {
    row["flow_id"].strip() for row in threats
}

unreferenced_flows = sorted(
    set(flow_by_id) - referenced_ids
)

passed = sum(r["status"] == "PASS" for r in results)
failed = len(results) - passed

report = {
    "dfd_flow_count": len(flows),
    "threat_count": len(threats),
    "passed": passed,
    "failed": failed,
    "consistency_percent": round(
        passed / len(results) * 100, 2
    ),
    "duplicate_dfd_flow_ids": duplicate_flows,
    "unreferenced_dfd_flows": unreferenced_flows,
    "scope": (
        "CSV-to-CSV comparison of flow ID, scenario, "
        "source, destination and data type. "
        "Does not verify PNG diagram contents."
    ),
}

csv_output = OUTPUT_DIR / "dfd_consistency_check.csv"
json_output = OUTPUT_DIR / "dfd_consistency_summary.json"

with csv_output.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f, fieldnames=list(results[0].keys())
    )
    writer.writeheader()
    writer.writerows(results)

with json_output.open("w", encoding="utf-8") as f:
    json.dump(
        report, f, indent=2, ensure_ascii=False
    )

print("=" * 60)
print("DFD - LINDDUN CONSISTENCY CHECK")
print("=" * 60)
print(f"DFD flows: {len(flows)}")
print(f"Threat hypotheses: {len(threats)}")
print(f"PASS: {passed}")
print(f"FAIL: {failed}")
print(f"Consistency: {report['consistency_percent']}%")
print(f"Duplicate DFD IDs: {duplicate_flows}")
print(f"Unreferenced DFD flows: {unreferenced_flows}")

if failed:
    print("\nISSUES:")
    for row in results:
        if row["status"] == "FAIL":
            print(
                row["threat_id"],
                row["flow_id"],
                row["issues"]
            )

print(f"\nDetail: {csv_output}")
print(f"Summary: {json_output}")
print("=" * 60)
