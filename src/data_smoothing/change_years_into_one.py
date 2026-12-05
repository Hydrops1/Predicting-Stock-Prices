import pandas as pd
from pathlib import Path

def convert_into_one_file():
    folder = Path(r"..\data\raw\year-by-year-data")
    files = list(folder.glob("*.csv"))
    df = pd.concat([pd.read_csv(file) for file in files], ignore_index=True)
    df.to_csv(folder / "combined_raw.csv", index=False)

    # print("Current directory:", Path.cwd())
    # print("Folder exists:", folder.exists())
    # print("Files:", files)