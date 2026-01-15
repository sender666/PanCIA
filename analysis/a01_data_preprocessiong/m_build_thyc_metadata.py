import argparse
from pathlib import Path

import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert ZJU-THYC.xlsx to metadata CSV for m_sortout_subjects.py."
    )
    parser.add_argument(
        "--input_xlsx",
        required=True,
        help="Path to ZJU-THYC.xlsx.",
    )
    parser.add_argument(
        "--output_csv",
        required=True,
        help="Path to write ZJU-THYC_pathology_has_radiology.csv.",
    )
    parser.add_argument(
        "--subject_id_col",
        default="住院号",
        help="Column containing subject IDs.",
    )
    parser.add_argument(
        "--series_id_col",
        default="影像编号",
        help="Column containing series IDs (must match NIfTI parent folder).",
    )
    parser.add_argument(
        "--study_date_col",
        default="确诊时间",
        help="Column containing study dates.",
    )
    parser.add_argument(
        "--pathology_id_col",
        default="病理号",
        help="Column containing pathology IDs.",
    )
    parser.add_argument(
        "--collection_name",
        default="ZJU-THYC",
        help="Collection Name value to apply for all rows.",
    )
    args = parser.parse_args()

    input_path = Path(args.input_xlsx)
    output_path = Path(args.output_csv)
    df = pd.read_excel(input_path)

    for col in (
        args.subject_id_col,
        args.series_id_col,
        args.study_date_col,
        args.pathology_id_col,
    ):
        if col not in df.columns:
            raise ValueError(f"Missing column in {input_path.name}: {col}")

    meta = pd.DataFrame(
        {
            "Subject ID": df[args.subject_id_col].astype(str).str.strip(),
            "Collection Name": args.collection_name,
            "Study Date": pd.to_datetime(df[args.study_date_col], errors="coerce").dt.strftime(
                "%Y-%m-%d"
            ),
            "Series ID": df[args.series_id_col].astype(str).str.strip(),
            "Pathology ID": df[args.pathology_id_col].astype(str).str.strip(),
        }
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    meta.to_csv(output_path, index=False)
    print(f"Wrote metadata CSV: {output_path}")


if __name__ == "__main__":
    main()
