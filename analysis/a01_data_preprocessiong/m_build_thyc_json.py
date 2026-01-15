import argparse
import json
from pathlib import Path


def collect_nifti_paths(radiology_dir: Path) -> list[str]:
    nifti_paths = sorted(radiology_dir.rglob("*.nii.gz"))
    return [str(p) for p in nifti_paths if "_ROI.nii.gz" not in p.name]


def collect_wsi_paths(pathology_dir: Path) -> list[str]:
    return [str(p) for p in sorted(pathology_dir.rglob("*.svs"))]


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate ZJU-THYC JSON lists.")
    parser.add_argument(
        "--radiology_dir",
        required=True,
        help="Root directory containing ZJU-THYC NIfTI files.",
    )
    parser.add_argument(
        "--pathology_dir",
        required=True,
        help="Root directory containing ZJU-THYC WSI (.svs) files.",
    )
    parser.add_argument(
        "--radiology_save_dir",
        required=True,
        help="Output directory for ZJU-THYC_included_nifti.json.",
    )
    parser.add_argument(
        "--pathology_save_dir",
        required=True,
        help="Output directory for ZJU-THYC_included_wsi.json.",
    )
    parser.add_argument(
        "--radiology_dataset",
        default="ZJU-THYC",
        help="Dataset name prefix for radiology JSON.",
    )
    parser.add_argument(
        "--pathology_dataset",
        default="ZJU-THYC",
        help="Dataset name prefix for pathology JSON.",
    )
    args = parser.parse_args()

    radiology_dir = Path(args.radiology_dir)
    pathology_dir = Path(args.pathology_dir)
    radiology_save_dir = Path(args.radiology_save_dir)
    pathology_save_dir = Path(args.pathology_save_dir)

    radiology_save_dir.mkdir(parents=True, exist_ok=True)
    pathology_save_dir.mkdir(parents=True, exist_ok=True)

    nifti_paths = collect_nifti_paths(radiology_dir)
    wsi_paths = collect_wsi_paths(pathology_dir)

    radiology_payload = {
        "included nifti": nifti_paths,
        "excluded nifti": [],
    }
    pathology_payload = {
        "included series": wsi_paths,
        "excluded series": [],
    }

    radiology_output = radiology_save_dir / f"{args.radiology_dataset}_included_nifti.json"
    pathology_output = pathology_save_dir / f"{args.pathology_dataset}_included_wsi.json"

    radiology_output.write_text(json.dumps(radiology_payload, indent=4))
    pathology_output.write_text(json.dumps(pathology_payload, indent=4))

    print(f"Radiology JSON: {radiology_output}")
    print(f"Pathology JSON: {pathology_output}")


if __name__ == "__main__":
    main()
