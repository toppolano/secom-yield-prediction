"""Download the UCI SECOM dataset (id 179) and save it as a CSV file in data/.

Usage (from the repository root):
    python scripts/download_data.py

Output:
    data/secom.csv   1,567 rows: class (-1 = pass, 1 = fail), timestamp,
                     Attribute 1 ... Attribute 590 (sensor/process signals)

Note: UCI does not mark a target column for SECOM, so ucimlrepo returns
no separate targets table. The label is the `class` column of the full table.
"""

from pathlib import Path

from ucimlrepo import fetch_ucirepo

SECOM_ID = 179
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)

    print(f"Downloading UCI dataset id={SECOM_ID} (SECOM)...")
    secom = fetch_ucirepo(id=SECOM_ID)
    table = secom.data.original

    path = DATA_DIR / "secom.csv"
    table.to_csv(path, index=False)
    print(f"Saved {path.relative_to(DATA_DIR.parent)}  shape={table.shape}")
    print("Data: McCann & Johnston (2008), UCI ML Repository, DOI 10.24432/C54305, CC BY 4.0")


if __name__ == "__main__":
    main()
