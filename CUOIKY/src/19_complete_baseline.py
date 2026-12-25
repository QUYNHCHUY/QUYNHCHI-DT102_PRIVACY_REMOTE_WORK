
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "privacy_risk_assessment.csv"
OUTPUT = ROOT / "results" / "baseline_assessment_final.csv"

# Diem va giai thich duoc de xuat theo kich ban mo phong.
# Day KHONG PHAI ket qua do thuc nghiem.

ASSESSMENTS = {
    "T001": (3, 3, "Employee names and email addresses may be exposed through meeting participant lists. The simulated baseline assumes identity visibility is possible with moderate privacy impact."),
    "T002": (3, 4, "Meeting audio and video may unintentionally expose personal or confidential information. The simulated baseline assumes limited meeting privacy safeguards, with potentially major consequences if sensitive content is disclosed."),
    "T003": (4, 3, "Employees may not receive clear information about meeting recording, retention periods, or access permissions. The simulated baseline assumes insufficient recording notices, making unawareness likely with moderate privacy impact."),
    "T004": (3, 3, "Meeting attendance metadata may be linked across multiple sessions to profile employee activities. The simulated baseline assumes limited restrictions on metadata retention and secondary use, making profiling possible with moderate privacy impact."),
    "T005": (3, 3, "Personal device identifiers may allow the organization or service provider to identify and track an employee. The simulated baseline assumes limited device identifier minimization, making identification possible with moderate privacy impact."),
    "T006": (3, 5, "Employees may store work credentials on personal devices with inconsistent security settings. The simulated baseline assumes limited device protection and credential management, making credential exposure possible with severe potential privacy consequences."),
    "T007": (4, 4, "Activity logs collected from personal devices may reveal employee working patterns and periods of inactivity. The simulated baseline assumes broad monitoring with limited data minimization, making activity detection likely and potentially causing major privacy impacts."),
    "T008": (3, 4, "Work documents stored on personal devices may be accessed by unauthorized users if device encryption, access restrictions, or secure storage are insufficient. The simulated baseline assumes inconsistent BYOD protection, making document exposure possible with major privacy consequences."),
    "T009": (3, 4, "Documents uploaded to cloud storage may be exposed through overly permissive sharing settings or insufficient access controls. The simulated baseline assumes inconsistent permission management, making unauthorized disclosure possible with major privacy consequences."),
    "T010": (4, 4, "Improper cloud file sharing may expose documents to unintended recipients when access permissions are overly broad. The simulated baseline assumes limited sharing restrictions, making unauthorized access likely with major privacy consequences."),
    "T011": (3, 3, "Cloud storage access logs may be linked over time to profile employee file access patterns and working behavior. The simulated baseline assumes limited restrictions on log retention and secondary use, making profiling possible with moderate privacy impact."),
    "T012": (4, 3, "Cloud backups may preserve personal data and evidence of employee activities after the original files have been deleted. The simulated baseline assumes limited backup retention controls and deletion procedures, making persistent evidence likely with moderate privacy impact."),
    "T013": (4, 3, "The same employee account may be linked across multiple online meetings, allowing attendance records and interaction patterns to be combined. The simulated baseline assumes persistent account identifiers and limited restrictions on metadata correlation, making identity linking likely with moderate privacy impact."),
    "T014": (4, 3, "Voice and video streams in online meetings may reveal participant identities even when display names are hidden. The simulated baseline assumes limited identity protection measures, making identification likely with moderate privacy impact."),
    "T015": (3, 5, "Stored meeting recordings may be accessed or shared by unauthorized individuals if access permissions and retention controls are insufficient. The simulated baseline assumes limited recording protection, making exposure possible with severe potential privacy consequences."),
    "T016": (4, 2, "Meeting attendance metadata may reveal whether an employee participated in a specific meeting. The simulated baseline assumes routine collection of attendance information, making detection likely with limited privacy impact."),
    "T017": (4, 3, "Persistent device identifiers may be linked across multiple work sessions to track the same personal device. The simulated baseline assumes insufficient identifier minimization, making tracking likely with moderate privacy impact."),
    "T018": (4, 3, "Employees may not understand which authentication metadata is collected, stored, or retained during login. The simulated baseline assumes insufficient privacy notices, making unawareness likely with moderate privacy impact."),
    "T019": (4, 4, "Activity logs may be correlated over time to create detailed profiles of employee behavior and working patterns. The simulated baseline assumes extensive logging and limited restrictions on secondary use, making profiling likely with major privacy consequences."),
    "T020": (4, 4, "Employees may not be adequately informed about the scope of monitoring performed on their personal devices. The simulated baseline assumes unclear monitoring policies, making undisclosed monitoring likely with major privacy impact."),
    "T021": (3, 4, "Work files may remain on personal devices after they are no longer needed. The simulated baseline assumes inconsistent local deletion and retention procedures, making improper retention possible with major privacy consequences."),
    "T022": (4, 3, "Metadata embedded in uploaded documents may reveal the identity of authors or other individuals. The simulated baseline assumes metadata is not consistently removed, making identification likely with moderate privacy impact."),
    "T023": (4, 4, "Shared cloud links may allow unintended recipients to access documents when permissions are overly broad. The simulated baseline assumes insufficient link restrictions and access reviews, making unauthorized sharing likely with major privacy consequences."),
    "T024": (4, 3, "Cloud access logs may preserve evidence of individual actions for extended periods. The simulated baseline assumes limited log retention restrictions, making persistent evidence likely with moderate privacy impact."),
    "T025": (4, 3, "Users may not know how long backup copies of their documents and personal information are retained. The simulated baseline assumes unclear backup retention policies, making unawareness likely with moderate privacy impact."),
}

with SOURCE.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    columns = reader.fieldnames
    rows = list(reader)

if not columns:
    raise ValueError("File CSV khong co header")

required = {
    "threat_id",
    "baseline_likelihood",
    "baseline_impact",
    "baseline_risk",
    "baseline_rationale",
}

if not required.issubset(columns):
    raise ValueError("File CSV thieu cot can thiet")

expected = set(ASSESSMENTS)
actual = [row["threat_id"].strip() for row in rows]

if len(actual) != 25 or set(actual) != expected:
    raise ValueError("Danh sach threat_id khong dung 25 gia thuyet")

if len(actual) != len(set(actual)):
    raise ValueError("Co threat_id bi trung")

for row in rows:
    threat_id = row["threat_id"].strip()
    likelihood, impact, rationale = ASSESSMENTS[threat_id]

    # Bao ve du lieu nhap tay: neu da co du 4 cot,
    # giu nguyen gia tri va chi kiem tra phep tinh.
    fields = [
        "baseline_likelihood",
        "baseline_impact",
        "baseline_risk",
        "baseline_rationale",
    ]
    values = [(row.get(c) or "").strip() for c in fields]

    if all(values):
        l = int(row["baseline_likelihood"])
        i = int(row["baseline_impact"])
        r = int(row["baseline_risk"])
        if not (1 <= l <= 5 and 1 <= i <= 5 and r == l * i):
            raise ValueError(f"{threat_id}: diem nhap tay khong hop le")
        continue

    if any(values):
        raise ValueError(
            f"{threat_id}: dong co du lieu mot phan, "
            "can kiem tra truoc khi dien tu dong"
        )

    row["baseline_likelihood"] = str(likelihood)
    row["baseline_impact"] = str(impact)
    row["baseline_risk"] = str(likelihood * impact)
    row["baseline_rationale"] = rationale

with OUTPUT.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

print("=" * 55)
print("HOAN THANH DANH GIA BASELINE")
print(f"Tong so gia thuyet: {len(rows)}")
print("Da dien du 25/25 gia thuyet")
print(f"File ket qua: {OUTPUT}")
print("=" * 55)
