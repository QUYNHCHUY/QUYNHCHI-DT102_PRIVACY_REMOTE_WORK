
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data" / "remote_work_data_flows.csv"
OUTPUT = ROOT / "data" / "linddun_threat_register.csv"

# Các giả thuyết đe dọa ban đầu cho mô hình giả lập.
# Chưa phải các đe dọa đã được xác nhận qua thực nghiệm.
threat_templates = {
    "F01": ("Identifying", "Identity disclosure",
            "Meeting identity may identify an employee."),
    "F02": ("Disclosure", "Meeting content exposure",
            "Audio or video may expose private information."),
    "F03": ("Unawareness", "Recording without awareness",
            "Employees may not understand recording practices."),
    "F04": ("Linking", "Attendance profiling",
            "Meeting metadata may be linked across sessions."),
    "F05": ("Identifying", "Device fingerprinting",
            "Device identifiers may reveal a specific user."),
    "F06": ("Disclosure", "Credential exposure",
            "Authentication data may be exposed."),
    "F07": ("Detecting", "Employee activity monitoring",
            "Activity logs may reveal personal behavior."),
    "F08": ("Disclosure", "Work document exposure",
            "Work files may be exposed on personal devices."),
    "F09": ("Disclosure", "Uploaded document exposure",
            "Uploaded files may contain personal information."),
    "F10": ("Non-compliance", "Improper file sharing",
            "Sharing may violate applicable access policies."),
    "F11": ("Linking", "Access history profiling",
            "Access logs may reveal user behavior over time."),
    "F12": ("Non-repudiation", "Persistent backup evidence",
            "Backups may preserve evidence of user activities.")
}

with INPUT.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    reader = csv.DictReader(f)
    flows = list(reader)

required = {
    "flow_id", "scenario", "source",
    "destination", "data_type", "purpose"
}

if not flows:
    raise ValueError("File luong du lieu dang rong.")

if not required.issubset(reader.fieldnames or []):
    raise ValueError(
        f"Thieu cot: {required - set(reader.fieldnames or [])}"
    )

flow_ids = [r["flow_id"].strip() for r in flows]

if len(flow_ids) != len(set(flow_ids)):
    raise ValueError("Co flow_id trung lap.")

missing_templates = set(flow_ids) - set(threat_templates)

if missing_templates:
    raise ValueError(
        f"Chua co threat template: {sorted(missing_templates)}"
    )

rows = []

for index, flow in enumerate(flows, start=1):
    fid = flow["flow_id"].strip()

    category, threat_name, description = threat_templates[fid]

    rows.append({
        "threat_id": f"T{index:03d}",
        "scenario": flow["scenario"],
        "flow_id": fid,
        "source": flow["source"],
        "destination": flow["destination"],
        "data_type": flow["data_type"],
        "linddun_category": category,
        "threat_name": threat_name,
        "threat_description": description,
        "assessment_status": "Hypothesis"
    })

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f, fieldnames=list(rows[0].keys())
    )
    writer.writeheader()
    writer.writerows(rows)

print("===== LINDDUN THREAT REGISTER =====")
print("So luong luong du lieu:", len(flows))
print("So luong threat ban dau:", len(rows))
print("Da luu:", OUTPUT)
