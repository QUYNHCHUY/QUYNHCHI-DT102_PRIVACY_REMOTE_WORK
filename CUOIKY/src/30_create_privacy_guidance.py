
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

OUTPUT = ROOT / "data" / "privacy_user_guidance.csv"

guidance = [
    {
        "guide_id": "G01",
        "scenario": "Video Meeting",
        "title": "Check meeting recording",
        "instruction": (
            "Before joining, check whether recording is enabled "
            "and ask the organizer about its purpose and retention."
        ),
        "expected_action": "Identify recording status and purpose",
    },
    {
        "guide_id": "G02",
        "scenario": "Video Meeting",
        "title": "Control camera and microphone",
        "instruction": (
            "Turn off the camera and microphone when they are "
            "not required for the meeting."
        ),
        "expected_action": "Review camera and microphone settings",
    },
    {
        "guide_id": "G03",
        "scenario": "Video Meeting",
        "title": "Review meeting information",
        "instruction": (
            "Check what participant information is visible "
            "and avoid sharing unnecessary personal details."
        ),
        "expected_action": "Limit unnecessary personal information",
    },
    {
        "guide_id": "G04",
        "scenario": "BYOD",
        "title": "Protect personal devices",
        "instruction": (
            "Use a strong screen lock and install security "
            "updates before accessing company systems."
        ),
        "expected_action": "Check device security settings",
    },
    {
        "guide_id": "G05",
        "scenario": "BYOD",
        "title": "Separate work and personal files",
        "instruction": (
            "Store work files in an approved location and "
            "avoid copying them into personal folders."
        ),
        "expected_action": "Use an approved work storage location",
    },
    {
        "guide_id": "G06",
        "scenario": "BYOD",
        "title": "Understand device monitoring",
        "instruction": (
            "Review the organization's monitoring policy "
            "before enrolling a personal device."
        ),
        "expected_action": "Identify monitored data and permissions",
    },
    {
        "guide_id": "G07",
        "scenario": "Cloud Storage",
        "title": "Review sharing permissions",
        "instruction": (
            "Share documents only with intended recipients "
            "and use restricted access where available."
        ),
        "expected_action": "Check document access permissions",
    },
    {
        "guide_id": "G08",
        "scenario": "Cloud Storage",
        "title": "Avoid public sharing links",
        "instruction": (
            "Do not create public links for sensitive files "
            "unless explicitly authorized."
        ),
        "expected_action": "Use restricted sharing links",
    },
    {
        "guide_id": "G09",
        "scenario": "Cloud Storage",
        "title": "Review retention and backups",
        "instruction": (
            "Check the organization's retention policy "
            "and request deletion through approved procedures."
        ),
        "expected_action": "Identify retention and deletion procedures",
    },
]

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f,
        fieldnames=list(guidance[0].keys())
    )
    writer.writeheader()
    writer.writerows(guidance)

print("=" * 60)
print("PRIVACY USER GUIDANCE CREATED")
print("=" * 60)
print(f"Total guidance items: {len(guidance)}")

for scenario in [
    "Video Meeting",
    "BYOD",
    "Cloud Storage"
]:
    count = sum(
        g["scenario"] == scenario
        for g in guidance
    )
    print(f"{scenario}: {count}")

print(f"\nOutput: {OUTPUT}")
print("=" * 60)
