from pathlib import Path
import pandas as pd

# -----------------------------
# Project Path
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
input_file = BASE_DIR / "data" / "cleaned" / "cleaned_complaints.csv"

# -----------------------------
# Read Dataset
# -----------------------------
df = pd.read_csv(input_file)

print(df.shape)

# -----------------------------
# Validation 1: Duplicate IDs
# -----------------------------
duplicate_ids = df["unique_key"].duplicated().sum()

print("Duplicate Complaint IDs:", duplicate_ids)

if duplicate_ids == 0:
    print("PASS: No duplicate complaint IDs found.")
else:
    print(f"FAIL: {duplicate_ids} duplicate complaint IDs found.")

# -----------------------------
# Validation 2: Invalid Dates
# -----------------------------
df["created_date"] = pd.to_datetime(df["created_date"])
df["closed_date"] = pd.to_datetime(df["closed_date"])

invalid_dates = (
    (df["closed_date"].notna()) &
    (df["closed_date"] < df["created_date"])
).sum()

print("Invalid Date Records:", invalid_dates)

if invalid_dates == 0:
    print("PASS: All complaint dates are valid.")
else:
    print(f"FAIL: {invalid_dates} records have invalid dates.")

# -----------------------------
# Validation 3: Missing Values
# -----------------------------
critical_columns = [
    "unique_key",
    "created_date",
    "complaint_type",
    "agency",
    "status",
    "borough"
]

missing_critical = df[critical_columns].isnull().sum()

print("\nMissing Values in Critical Columns:")
print(missing_critical)

if missing_critical.sum() == 0:
    print("\nPASS: No missing values found.")
else:
    print("\nFAIL: Missing values found.")

# -----------------------------
# Validation 4: Coordinates
# -----------------------------
invalid_latitude = (
    (df["latitude"].notna()) &
    ((df["latitude"] < -90) | (df["latitude"] > 90))
).sum()

invalid_longitude = (
    (df["longitude"].notna()) &
    ((df["longitude"] < -180) | (df["longitude"] > 180))
).sum()

print("\nInvalid Latitude:", invalid_latitude)
print("Invalid Longitude:", invalid_longitude)

if invalid_latitude == 0 and invalid_longitude == 0:
    print("PASS: Coordinates are valid.")
else:
    print("FAIL: Invalid coordinates found.")

# -----------------------------
# Validation 5: Status
# -----------------------------
valid_status = [
    "Open",
    "Closed",
    "In Progress"
]

invalid_status = df[~df["status"].isin(valid_status)]

print("\nInvalid Status Records:", len(invalid_status))

if len(invalid_status) == 0:
    print("PASS: Status values are valid.")
else:
    print("FAIL: Invalid status values found.")

print("\n========== VALIDATION COMPLETED ==========")