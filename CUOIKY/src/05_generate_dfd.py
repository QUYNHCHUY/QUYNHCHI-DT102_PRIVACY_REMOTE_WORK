
import csv
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = ROOT / "data" / "remote_work_data_flows.csv"
OUTPUT_DIR = ROOT / "results" / "dfd"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


with INPUT_FILE.open(
    "r", encoding="utf-8-sig", newline=""
) as f:
    reader = csv.DictReader(f)

    print("Ten cac cot CSV:", reader.fieldnames)

    flows = list(reader)

    if "scenario" not in (reader.fieldnames or []):
        raise ValueError(
            "File CSV khong co cot scenario. "
            "Hay kiem tra dong tieu de va dau phan cach."
        )


scenarios = {
    "Video Meeting": "video_meeting_dfd.png",
    "BYOD": "byod_dfd.png",
    "Cloud Storage": "cloud_storage_dfd.png"
}

for scenario, filename in scenarios.items():
    selected = [
        row for row in flows
        if row["scenario"] == scenario
    ]

    if not selected:
        print("Khong co du lieu:", scenario)
        continue

    fig, ax = plt.subplots(figsize=(15, 9))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis("off")

    nodes = sorted(set(
        [r["source"] for r in selected] +
        [r["destination"] for r in selected]
    ))

    positions = {}

    for i, node in enumerate(nodes):
        x = 2 + (i % 3) * 5
        y = 8 - (i // 3) * 3
        positions[node] = (x, y)

        rect = FancyBboxPatch(
            (x - 1.3, y - 0.5),
            2.6,
            1,
            boxstyle="round,pad=0.15",
            linewidth=1.5,
            edgecolor="black",
            facecolor="white"
        )

        ax.add_patch(rect)

        ax.text(
            x, y,
            textwrap.fill(node, 18),
            ha="center",
            va="center",
            fontsize=10
        )

    for row in selected:
        source = positions[row["source"]]
        destination = positions[row["destination"]]

        arrow = FancyArrowPatch(
            source,
            destination,
            arrowstyle="->",
            mutation_scale=15,
            linewidth=1.5,
            color="black",
            shrinkA=45,
            shrinkB=45,
            connectionstyle="arc3,rad=0.08"
        )

        ax.add_patch(arrow)

        mid_x = (source[0] + destination[0]) / 2
        mid_y = (source[1] + destination[1]) / 2

        ax.text(
            mid_x,
            mid_y + 0.25,
            row["flow_id"],
            fontsize=10,
            ha="center",
            bbox={
                "facecolor": "white",
                "edgecolor": "none",
                "pad": 2
            }
        )

    ax.set_title(
        f"Data Flow Diagram - {scenario}",
        fontsize=17,
        pad=20
    )

    output = OUTPUT_DIR / filename

    plt.savefig(output, dpi=200, bbox_inches="tight")
    plt.close()

    print("Da tao:", output)

print("HOAN THANH TAO 3 SO DO DFD")
