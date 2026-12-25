
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "dfd"
OUT.mkdir(parents=True, exist_ok=True)


def boundary(ax, x, y, w, h, label):
    ax.add_patch(Rectangle(
        (x, y), w, h,
        fill=False, linestyle="--",
        edgecolor="gray", linewidth=1.5
    ))
    ax.text(
        x + w / 2, y + h - 0.35,
        label, ha="center", fontsize=10
    )


def entity(ax, x, y, label):
    ax.add_patch(Rectangle(
        (x - 0.9, y - 0.4), 1.8, 0.8,
        facecolor="#E2E8F0", edgecolor="black"
    ))
    ax.text(x, y, label, ha="center", va="center", fontsize=10)


def process(ax, x, y, label):
    ax.add_patch(Circle(
        (x, y), 0.85,
        facecolor="#CCFBF1", edgecolor="black"
    ))
    ax.text(x, y, label, ha="center", va="center", fontsize=10)


def store(ax, x, y, label):
    ax.add_patch(Rectangle(
        (x - 1, y - 0.4), 2, 0.8,
        facecolor="#DBEAFE", edgecolor="black"
    ))
    ax.plot([x - 1, x + 1], [y - 0.3, y - 0.3], color="black")
    ax.plot([x - 1, x + 1], [y + 0.3, y + 0.3], color="black")
    ax.text(x, y, label, ha="center", va="center", fontsize=9)


def flow(ax, start, end, label, lx, ly):
    ax.add_patch(FancyArrowPatch(
        start, end,
        arrowstyle="->", mutation_scale=16,
        linewidth=1.5, color="black"
    ))
    ax.text(
        lx, ly, label,
        ha="center", fontsize=9,
        bbox={"facecolor": "white", "edgecolor": "none", "pad": 2}
    )


def create_byod():
    fig, ax = plt.subplots(figsize=(15, 9))
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 10)
    ax.axis("off")

    boundary(ax, 0.4, 1, 4.0, 8, "Personal Device")
    boundary(ax, 4.7, 1, 9.8, 8, "Organization Systems")

    entity(ax, 1.5, 6.8, "Employee")
    entity(ax, 2.8, 4.5, "Personal Device")

    process(ax, 7.0, 5.5, "P2\nCompany\nSystem")
    process(ax, 11.4, 7.0, "P3\nSecurity\nMonitoring")

    store(ax, 11.4, 3.5, "D2\nWork Documents")

    flow(ax, (3.7, 4.8), (6.2, 5.3),
         "F05: Device ID", 5.0, 5.3)

    flow(ax, (2.4, 6.8), (6.2, 5.9),
         "F06: Credentials", 4.5, 6.8)

    
    
    # F07: Device logs sent directly to Security Monitoring
    # Route above P2 to avoid crossing the process
    ax.plot(
        [3.5, 4.2, 4.2, 10.7],
        [4.9, 4.9, 8.0, 8.0],
        color="black",
        linewidth=1.5
    )

    ax.annotate(
        "",
        xy=(11.0, 7.6),
        xytext=(10.7, 8.0),
        arrowprops={
            "arrowstyle": "->",
            "linewidth": 1.5,
            "color": "black"
        }
    )

    ax.text(
        7.5, 8.2,
        "F07: Activity Logs",
        ha="center",
        fontsize=10,
        bbox={
            "facecolor": "white",
            "edgecolor": "none"
        }
    )



    
    # I03: Company System retrieves documents
    flow(
        ax,
        (10.4, 3.5),
        (7.5, 4.8),
        "I03: Retrieve Documents",
        9.0, 3.8
    )

    # F08: Company System sends documents to device
    flow(
        ax,
        (6.2, 5.0),
        (3.7, 4.3),
        "F08: Work Documents",
        5.0, 4.0
    )


    ax.set_title("Standardized DFD - BYOD", fontsize=18)

    output = OUT / "byod_dfd_standard.png"
    plt.savefig(output, dpi=250, bbox_inches="tight")
    plt.close()
    print("Da tao:", output)


def create_cloud():
    fig, ax = plt.subplots(figsize=(15, 9))
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 10)
    ax.axis("off")

    boundary(ax, 0.4, 1, 3.4, 8, "User Environment")
    boundary(ax, 4.1, 1, 7.0, 8, "Cloud Provider")
    boundary(ax, 11.4, 1, 3.1, 8, "Organization")

    entity(ax, 1.9, 5.0, "Employee")
    entity(ax, 12.9, 6.8, "Colleague")
    entity(ax, 12.9, 3.5, "Employer")

    process(ax, 6.5, 5.0, "P4\nCloud\nPlatform")

    store(ax, 9.5, 7.2, "D3\nCloud Files")
    store(ax, 9.5, 2.8, "D4\nBackup")

    flow(ax, (2.8, 5), (5.65, 5),
         "F09: Documents", 4.2, 5.4)

    flow(ax, (7.3, 5.4), (12.0, 6.8),
         "F10: Shared Files", 10.0, 6.4)

    flow(ax, (7.3, 4.6), (12.0, 3.5),
         "F11: Access Logs", 10.0, 3.7)

    flow(ax, (7.1, 4.3), (8.7, 2.8),
         "F12: Backup Data", 7.8, 3.2)

    ax.set_title("Standardized DFD - Cloud Storage", fontsize=18)
    
    # Internal data flows of Cloud Storage
    # I01: Store uploaded files
    flow(
        ax,
        (7.1, 5.6),
        (8.9, 7.0),
        "I01: Store Files",
        7.8, 6.5
    )

    # I02: Retrieve files for sharing
    flow(
        ax,
        (9.0, 6.8),
        (7.2, 5.7),
        "I02: Retrieve Files",
        9.0, 5.9
    )


    output = OUT / "cloud_storage_dfd_standard.png"
    plt.savefig(output, dpi=250, bbox_inches="tight")
    plt.close()
    print("Da tao:", output)


if __name__ == "__main__":
    create_byod()
    create_cloud()
    print("HOAN THANH 2 SO DO DFD")
