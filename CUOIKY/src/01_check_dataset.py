
import json
import csv
import hashlib
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = (
    ROOT / "oscal-content-main"
    / "nist.gov" / "SP800-53" / "rev5" / "json"
)

RESULTS_DIR = ROOT / "results"
RESULTS_DIR.mkdir(exist_ok=True)

FILES = {
    "full_catalog": "NIST_SP-800-53_rev5_catalog.json",
    "privacy_profile": "NIST_SP-800-53_rev5_PRIVACY-baseline_profile.json",
    "privacy_resolved": "NIST_SP-800-53_rev5_PRIVACY-baseline-resolved-profile_catalog.json",
}


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def collect_controls(groups):
    controls = []

    for group in groups:
        controls.extend(group.get("controls", []))
        controls.extend(collect_controls(group.get("groups", [])))

    return controls


def main():
    manifest = []
    all_ids = []

    for label, filename in FILES.items():
        path = DATA_DIR / filename

        if not path.is_file():
            print(f"KHONG TIM THAY: {path}")
            continue

        with path.open("r", encoding="utf-8") as f:
            document = json.load(f)

        root_type = next(iter(document))
        content = document[root_type]

        controls = []
        if root_type == "catalog":
            controls = content.get("controls", [])
            controls += collect_controls(content.get("groups", []))

        ids = [c.get("id") for c in controls if c.get("id")]

        if label == "full_catalog":
            all_ids = ids

        metadata = content.get("metadata", {})

        manifest.append({
            "label": label,
            "filename": filename,
            "sha256": sha256_file(path),
            "size_bytes": path.stat().st_size,
            "root_type": root_type,
            "title": metadata.get("title", ""),
            "version": metadata.get("version", ""),
            "last_modified": metadata.get("last-modified", ""),
            "control_count": len(ids),
            "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        })

        print(f"\nFILE: {filename}")
        print(f"Loai OSCAL: {root_type}")
        print(f"So controls truc tiep: {len(ids)}")
        print(f"SHA256: {sha256_file(path)}")

    output = RESULTS_DIR / "dataset_manifest.csv"

    with output.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "label", "filename", "sha256", "size_bytes",
                "root_type", "title", "version", "last_modified",
                "control_count", "checked_at_utc"
            ]
        )
        writer.writeheader()
        writer.writerows(manifest)

    print("\nTong control IDs trong full catalog:", len(all_ids))
    print("So ID duy nhat:", len(set(all_ids)))
    print("So ID trung lap:", len(all_ids) - len(set(all_ids)))
    print("Da luu:", output)


if __name__ == "__main__":
    main()

