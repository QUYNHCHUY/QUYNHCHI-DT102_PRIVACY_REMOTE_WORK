
import csv
import json
from pathlib import Path
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parent.parent

RISK_FILE = ROOT / "results" / "privacy_risk_comparison.csv"
MAPPING_FILE = ROOT / "data" / "linddun_oscal_mapping_final.csv"
THREAT_FILE = ROOT / "data" / "linddun_threat_register_expanded.csv"

OUTPUT_DIR = ROOT / "results" / "quality"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


risks = load_csv(RISK_FILE)
mappings = load_csv(MAPPING_FILE)
threats = load_csv(THREAT_FILE)

risk_by_id = {r["threat_id"].strip(): r for r in risks}
threat_by_id = {r["threat_id"].strip(): r for r in threats}

mapping_by_id = defaultdict(list)

for m in mappings:
    mapping_by_id[m["threat_id"].strip()].append(m)

all_ids = sorted(
    set(risk_by_id)
    | set(threat_by_id)
    | set(mapping_by_id)
)

trace_rows = []

for threat_id in all_ids:
    risk = risk_by_id.get(threat_id, {})
    threat = threat_by_id.get(threat_id, {})
    linked = mapping_by_id.get(threat_id, [])

    verified_catalog = [
        m for m in linked
        if m.get("catalog_status", "").strip()
        in ("Privacy Baseline", "Full Catalog Only")
    ]

    not_found = [
        m for m in linked
        if m.get("catalog_status", "").strip()
        == "Not Found"
    ]

    flow_id = (
        risk.get("flow_id")
        or threat.get("flow_id")
        or ""
    ).strip()

    has_risk = bool(risk)
    has_threat = bool(threat)
    has_flow_reference = bool(flow_id)
    has_catalog_mapping = bool(verified_catalog)

    trace_rows.append({
        "threat_id": threat_id,
        "scenario": (
            risk.get("scenario")
            or threat.get("scenario")
            or ""
        ),
        "flow_id": flow_id,
        "in_threat_register": has_threat,
        "in_risk_assessment": has_risk,
        "has_flow_reference": has_flow_reference,
        "has_catalog_mapping": has_catalog_mapping,
        "catalog_mapping_count": len(verified_catalog),
        "not_found_mapping_count": len(not_found),
        "baseline_risk": risk.get("baseline_risk", ""),
        "residual_risk": risk.get("residual_risk", ""),
        "traceable": (
            has_threat
            and has_risk
            and has_flow_reference
            and has_catalog_mapping
        ),
    })


total = len(trace_rows)
traceable = sum(r["traceable"] for r in trace_rows)

categories = sorted({
    r.get("linddun_category", "").strip()
    for r in threats
    if r.get("linddun_category", "").strip()
})

scenarios = Counter(
    r.get("scenario", "").strip()
    for r in threats
)

summary = {
    "total_threat_ids": total,
    "threat_register_count": len(threats),
    "risk_assessment_count": len(risks),
    "nist_mapping_count": len(mappings),
    "observed_linddun_categories": categories,
    "observed_category_count": len(categories),
    "scenario_distribution": dict(scenarios),
    "traceable_count": traceable,
    "traceability_percent": (
        round(traceable / total * 100, 2)
        if total else 0
    ),
    "limitations": [
        "Flow reference presence does not prove DFD consistency.",
        "Catalog mapping does not prove control implementation.",
        "Observed LINDDUN categories do not prove complete threat coverage.",
        "Residual scores are hypothetical scenario estimates."
    ]
}

trace_file = OUTPUT_DIR / "traceability_matrix.csv"
summary_file = OUTPUT_DIR / "coverage_traceability_summary.json"

write_csv(
    trace_file,
    trace_rows,
    list(trace_rows[0].keys())
)

with summary_file.open("w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

print("=" * 60)
print("COVERAGE & TRACEABILITY CHECK")
print("=" * 60)

print(f"Threat IDs: {total}")
print(f"Threat register rows: {len(threats)}")
print(f"Risk assessment rows: {len(risks)}")
print(f"NIST mappings: {len(mappings)}")
print(f"LINDDUN categories observed: {len(categories)}")
print(f"Traceable records: {traceable}/{total}")
print(f"Traceability: {summary['traceability_percent']}%")

print("\nScenario distribution:")
for scenario, count in scenarios.items():
    print(f"  {scenario}: {count}")

print(f"\nTraceability matrix: {trace_file}")
print(f"Summary: {summary_file}")
print("=" * 60)
