from pathlib import Path
import os

import pandas as pd
from sqlalchemy import create_engine


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Cleaned dataset path
CSV_FILE = BASE_DIR / "data" / "cleaned" / "cleaned_complaints.csv"


# Get PostgreSQL connection URL from environment variable
DATABASE_URL = os.getenv("CITYPULSE_DATABASE_URL")

if not DATABASE_URL:
    raise ValueError(
        "CITYPULSE_DATABASE_URL environment variable is not set."
    )


# Check whether cleaned file exists
if not CSV_FILE.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found: {CSV_FILE}"
    )


# Create PostgreSQL connection
engine = create_engine(DATABASE_URL)


# Read cleaned dataset
print(f"Reading cleaned dataset: {CSV_FILE}")

df = pd.read_csv(CSV_FILE)

print(f"Rows to load: {len(df)}")
print(f"Columns: {len(df.columns)}")


# Load data into PostgreSQL
# 'replace' prevents duplicate rows when the pipeline runs again
df.to_sql(
    "complaints",
    con=engine,
    if_exists="replace",
    index=False
)


print("Data loaded successfully into PostgreSQL!")
