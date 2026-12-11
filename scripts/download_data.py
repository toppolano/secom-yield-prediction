"""Download the UCI SECOM dataset (id 179) and save it as CSV files in data/.

Usage (from the repository root):
    python scripts/download_data.py

Output:
    data/secom_features.csv   591 process signals per sample
    data/secom_targets.csv    label per sample (-1 = pass, 1 = fail)
    data/secom_variables.csv  variable descriptions from UCI
"""

from pathlib import Path

from ucimlrepo import fetch_ucirepo

SECOM_ID = 179
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)

    print(f"Downloading UCI dataset id={SECOM_ID} (SECOM)...")
    secom = fetch_ucirepo(id=SECOM_ID)

    files = {
        "secom_features.csv": secom.data.features,
        "secom_targets.csv": secom.data.targets,
        "secom_variables.csv": secom.variables,
    }
    for name, frame in files.items():
        path = DATA_DIR / name
        frame.to_csv(path, index=False)
        print(f"Saved {path.relative_to(DATA_DIR.parent)}  shape={frame.shape}")

    print("Done. License: CC BY 4.0 – https://archive.ics.uci.edu/dataset/179/secom")


if __name__ == "__main__":
    main()
