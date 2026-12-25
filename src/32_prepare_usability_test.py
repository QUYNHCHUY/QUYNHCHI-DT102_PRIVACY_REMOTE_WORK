
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = ROOT / "results" / "usability"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

TASK_FILE = OUTPUT_DIR / "usability_test_tasks.csv"
RESPONSE_FILE = OUTPUT_DIR / "usability_responses_template.csv"

tasks = [
    {
        "task_id": "U01",
        "scenario": "Video Meeting",
        "related_guide_id": "G01",
        "task": (
            "Using a demonstration meeting, identify "
            "whether recording is enabled and where "
            "recording information can be found."
        ),
        "success_criteria": (
            "Participant correctly identifies recording "
            "status or explains how to verify it."
        ),
    },
    {
        "task_id": "U02",
        "scenario": "Video Meeting",
        "related_guide_id": "G02",
        "task": (
            "Locate the camera and microphone controls "
            "in a demonstration meeting."
        ),
        "success_criteria": (
            "Participant identifies both controls."
        ),
    },
    {
        "task_id": "U03",
        "scenario": "BYOD",
        "related_guide_id": "G04",
        "task": (
            "Identify where to check screen lock "
            "and software update settings."
        ),
        "success_criteria": (
            "Participant identifies both settings."
        ),
    },
    {
        "task_id": "U04",
        "scenario": "BYOD",
        "related_guide_id": "G06",
        "task": (
            "Read a sample device monitoring notice "
            "and identify what information is collected."
        ),
        "success_criteria": (
            "Participant identifies at least one "
            "data category stated in the sample notice."
        ),
    },
    {
        "task_id": "U05",
        "scenario": "Cloud Storage",
        "related_guide_id": "G07",
        "task": (
            "Inspect the sharing permissions of "
            "a sample cloud document."
        ),
        "success_criteria": (
            "Participant identifies who can access "
            "the sample document."
        ),
    },
    {
        "task_id": "U06",
        "scenario": "Cloud Storage",
        "related_guide_id": "G08",
        "task": (
            "Choose a restricted sharing option "
            "instead of a public link for a sample file."
        ),
        "success_criteria": (
            "Participant selects a restricted "
            "sharing option."
        ),
    },
]

with TASK_FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f, fieldnames=list(tasks[0].keys())
    )
    writer.writeheader()
    writer.writerows(tasks)

response_fields = [
    "participant_id",
    "task_id",
    "completed",
    "completion_time_seconds",
    "clarity_rating_1_to_5",
    "difficulty_rating_1_to_5",
    "participant_comment",
    "observer_note",
]

with RESPONSE_FILE.open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    writer = csv.DictWriter(
        f, fieldnames=response_fields
    )
    writer.writeheader()

print("=" * 60)
print("USABILITY TEST PREPARATION COMPLETE")
print("=" * 60)
print(f"Tasks: {len(tasks)}")
print(f"Task file: {TASK_FILE}")
print(f"Response template: {RESPONSE_FILE}")
print("Participant responses: NOT COLLECTED")
print("=" * 60)
