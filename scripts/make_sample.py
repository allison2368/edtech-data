"""Build data/sample from a local copy of the full OULAD.

Input: the seven OULAD CSVs in a directory (the KaggleHub cache or a manual download).
Output: data/sample/, containing only module AAA (presentations 2013J and 2014J).
Every enrollment, assessment, VLE site, and click row for that module is kept, so the
notebook can run without Kaggle credentials. Reported results in the notebook use the
full seven-module dataset, not this sample.

Usage:
    python scripts/make_sample.py /path/to/directory/with/csvs
"""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "sample"
MODULE = "AAA"


def find(directory: Path, stem: str) -> Path:
    hits = [p for p in directory.rglob("*.csv") if p.stem.lower().replace("_", "") == stem.lower().replace("_", "")]
    if not hits:
        raise FileNotFoundError(f"{stem}.csv not found under {directory}")
    return hits[0]


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: python scripts/make_sample.py /path/to/oulad_csvs")
    src = Path(sys.argv[1])
    OUT.mkdir(parents=True, exist_ok=True)

    info = pd.read_csv(find(src, "studentInfo"))
    info = info[info["code_module"] == MODULE]
    reg = pd.read_csv(find(src, "studentRegistration"))
    reg = reg[reg["code_module"] == MODULE]
    courses = pd.read_csv(find(src, "courses"))
    courses = courses[courses["code_module"] == MODULE]
    assessments = pd.read_csv(find(src, "assessments"))
    assessments = assessments[assessments["code_module"] == MODULE]
    vle = pd.read_csv(find(src, "vle"))
    vle = vle[vle["code_module"] == MODULE]

    assessment_ids = set(assessments["id_assessment"])
    sa_parts = []
    for chunk in pd.read_csv(find(src, "studentAssessment"), chunksize=200_000):
        sa_parts.append(chunk[chunk["id_assessment"].isin(assessment_ids)])
    student_assessment = pd.concat(sa_parts, ignore_index=True)

    vle_parts = []
    for chunk in pd.read_csv(find(src, "studentVle"), chunksize=500_000):
        vle_parts.append(chunk[chunk["code_module"] == MODULE])
    student_vle = pd.concat(vle_parts, ignore_index=True)

    tables = {
        "studentInfo": info,
        "studentRegistration": reg,
        "courses": courses,
        "assessments": assessments,
        "vle": vle,
        "studentAssessment": student_assessment,
        "studentVle": student_vle,
    }
    lines = [
        "Open University Learning Analytics Dataset, module AAA only.",
        "Extracted for a credential-free demo run of main_notebook.ipynb.",
        "License: CC BY 4.0. Cite Kuzilek, Hlosta, and Zdrahal (2017), https://doi.org/10.1038/sdata.2017.171",
        "The numbers printed in the notebook were computed on all seven modules, not on this sample.",
        "",
    ]
    for name, df in tables.items():
        path = OUT / f"{name}.csv"
        df.to_csv(path, index=False)
        lines.append(f"{name}.csv  rows={len(df)}  cols={list(df.columns)}")
        print(f"wrote {path.name:24s} {len(df):8d} rows")
    (OUT / "README.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
