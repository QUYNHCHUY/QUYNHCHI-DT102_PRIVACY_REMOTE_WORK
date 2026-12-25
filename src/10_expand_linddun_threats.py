
import csv
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data" / "linddun_threat_register.csv"
OUTPUT = ROOT / "data" / "linddun_threat_register_expanded.csv"

with INPUT.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    original = list(reader)
    fields = list(reader.fieldnames or [])

if len(original) != 12:
    raise ValueError(
        f"Expected 12 initial threats, found {len(original)}"
    )

if "assessment_status" not in fields:
    raise ValueError("Missing assessment_status column")

existing_ids = [row["threat_id"] for row in original]

if len(existing_ids) != len(set(existing_ids)):
    raise ValueError("Duplicate threat IDs")

by_flow = {row["flow_id"]: row for row in original}

additional = [
    ("F01", "Linking", "Cross-meeting identity linking",
     "The same account identity can link multiple meetings."),
    ("F02", "Identifying", "Participant identification",
     "Voice or video may reveal participant identity."),
    ("F03", "Disclosure", "Recording exposure",
     "Stored meeting recordings may be accessed improperly."),
    ("F04", "Detecting", "Attendance detection",
     "Metadata may reveal whether an employee attended."),
    ("F05", "Linking", "Device tracking across sessions",
     "Persistent device IDs may link multiple sessions."),
    ("F06", "Unawareness", "Unclear authentication collection",
     "Users may not know which login metadata is retained."),
    ("F07", "Linking", "Behavioral profiling",
     "Activity logs may be linked to build behavior profiles."),
    ("F07", "Unawareness", "Undisclosed monitoring",
     "Employees may not know the scope of device monitoring."),
    ("F08", "Non-compliance", "Improper local retention",
     "Work files may remain on personal devices beyond policy."),
    ("F09", "Identifying", "Identity exposure in uploads",
     "Uploaded document metadata may identify individuals."),
    ("F10", "Disclosure", "Unauthorized sharing",
     "Shared links may expose documents to unintended users."),
    ("F11", "Non-repudiation", "Persistent access evidence",
     "Access logs may retain evidence of individual actions."),
    ("F12", "Unawareness", "Unclear backup retention",
     "Users may not know how long copies are retained.")
]

rows = [dict(row) for row in original]

for flow_id, category, name, description in additional:
    if flow_id not in by_flow:
        raise ValueError(f"Unknown flow ID: {flow_id}")

    base = by_flow[flow_id]
    new_id = f"T{len(rows) + 1:03d}"

    new_row = {
        "threat_id": new_id,
        "scenario": base["scenario"],
        "flow_id": flow_id,
        "source": base["source"],
        "destination": base["destination"],
        "data_type": base["data_type"],
        "linddun_category": category,
        "threat_name": name,
        "threat_description": description,
        "assessment_status": "Hypothesis"
    }

    rows.append(new_row)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

counts = Counter(row["scenario"] for row in rows)

print("===== EXPANDED LINDDUN REGISTER =====")
print("Original threats:", len(original))
print("Additional threats:", len(additional))
print("Total threats:", len(rows))

for scenario, count in sorted(counts.items()):
    print(f"{scenario}: {count}")

print("Saved:", OUTPUT)
