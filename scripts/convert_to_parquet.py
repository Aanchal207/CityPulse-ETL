from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "cleaned" / "cleaned_complaints.csv"
OUTPUT_FILE = BASE_DIR / "data" / "cleaned" / "cleaned_complaints.parquet"

if not INPUT_FILE.exists():
    raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

print(f"Reading: {INPUT_FILE}")

df = pd.read_csv(INPUT_FILE)

print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")

df.to_parquet(
    OUTPUT_FILE,
    engine="pyarrow",
    index=False
)

print(f"Parquet created successfully: {OUTPUT_FILE}")
