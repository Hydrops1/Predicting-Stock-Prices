import pandas as pd
from pathlib import Path

folder = Path(r"..\data\raw\data_without_duplicates")
files = list(folder.glob("*.csv"))
df = pd.concat([pd.read_csv(file) for file in files], ignore_index=True)
df.to_csv(folder / "combined_raw.csv", index=False)

# print("Current directory:", Path.cwd())
# print("Folder exists:", folder.exists())
# print("Files:", files)