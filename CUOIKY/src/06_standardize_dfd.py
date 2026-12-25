
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import (
    Rectangle, Circle, FancyArrowPatch
)

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT / "results" / "dfd"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

fig, ax = plt.subplots(figsize=(15, 9))
ax.set_xlim(0, 15)
ax.set_ylim(0, 10)
ax.axis("off")

# =====================================
# 1. TRUST BOUNDARIES
# =====================================

boundaries = [
    (0.4, 1.1, 3.0, 7.9, "Employee Environment"),
    (3.7, 1.1, 7.1, 7.9, "Meeting Service Environment"),
    (11.1, 1.1, 3.4, 7.9, "Organization Environment")
]

for x, y, w, h, label in boundaries:
    rect = Rectangle(
        (x, y), w, h,
        fill=False,
        linestyle="--",
        linewidth=1.5,
        edgecolor="gray"
    )
    ax.add_patch(rect)
    ax.text(
        x + w / 2, y + h - 0.35,
        label, ha="center", fontsize=11
    )

# =====================================
# 2. EXTERNAL ENTITIES
# =====================================

def entity(x, y, label):
    rect = Rectangle(
        (x - 1.0, y - 0.4),
        2.0, 0.8,
        facecolor="#E2E8F0",
        edgecolor="black",
        linewidth=1.5
    )
    ax.add_patch(rect)
    ax.text(x, y, label, ha="center", va="center", fontsize=11)


entity(1.9, 5.0, "Employee")
entity(12.8, 5.0, "Employer")

# =====================================
# 3. PROCESS
# =====================================

process = Circle(
    (6.0, 5.0), 1.0,
    facecolor="#CCFBF1",
    edgecolor="black",
    linewidth=1.5
)

ax.add_patch(process)

ax.text(
    6.0, 5.0,
    "P1\nMeeting\nPlatform",
    ha="center",
    va="center",
    fontsize=11
)

# =====================================
# 4. DATA STORE
# =====================================

store = Rectangle(
    (8.2, 7.0),
    2.1, 0.9,
    facecolor="#DBEAFE",
    edgecolor="black",
    linewidth=1.5
)

ax.add_patch(store)

ax.plot([8.2, 10.3], [7.12, 7.12], color="black")
ax.plot([8.2, 10.3], [7.78, 7.78], color="black")

ax.text(
    9.25, 7.45,
    "D1\nRecording Store",
    ha="center",
    va="center",
    fontsize=10
)

# =====================================
# 5. DATA FLOWS
# =====================================

def flow(start, end, label, label_pos):
    arrow = FancyArrowPatch(
        start,
        end,
        arrowstyle="->",
        mutation_scale=17,
        linewidth=1.5,
        color="black"
    )

    ax.add_patch(arrow)

    ax.text(
        label_pos[0],
        label_pos[1],
        label,
        ha="center",
        va="center",
        fontsize=10,
        bbox={
            "facecolor": "white",
            "edgecolor": "none",
            "pad": 3
        }
    )


flow(
    (2.9, 5.35), (5.0, 5.35),
    "F01: Identity data",
    (4.0, 5.75)
)

flow(
    (2.9, 4.65), (5.0, 4.65),
    "F02: Audio / Video",
    (4.0, 4.25)
)

flow(
    (6.7, 5.7), (8.5, 7.0),
    "F03: Recording",
    (7.9, 6.55)
)

flow(
    (7.0, 5.0), (11.8, 5.0),
    "F04: Attendance metadata",
    (9.5, 5.45)
)

# =====================================
# 6. TITLE AND LEGEND
# =====================================

ax.set_title(
    "Standardized DFD - Video Meeting",
    fontsize=18,
    pad=20
)

ax.text(
    7.5, 0.55,
    "Rectangle: External Entity | "
    "Circle: Process | "
    "Double-line Rectangle: Data Store | "
    "Dashed Box: Trust Boundary",
    ha="center",
    fontsize=10
)

output = OUTPUT_DIR / "video_meeting_dfd_standard.png"

plt.savefig(
    output,
    dpi=250,
    bbox_inches="tight"
)

plt.close()

print("===== STANDARDIZED DFD =====")
print("Scenario: Video Meeting")
print("External entities: 2")
print("Processes: 1")
print("Data stores: 1")
print("Data flows: 4")
print("Trust boundaries: 3")
print("Saved:", output)
