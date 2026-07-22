import os
import pandas as pd

# Project root path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# File paths
RAW_FILE = os.path.join(BASE_DIR, "data", "raw", "sample.csv")
CLEAN_FILE = os.path.join(BASE_DIR, "data", "cleaned", "cleaned_complaints.csv")

# Read dataset
df = pd.read_csv(RAW_FILE)

print(df.shape)

columns_to_keep = [
    "unique_key",
    "created_date",
    "closed_date",
    "agency",
    "agency_name",
    "complaint_type",
    "descriptor",
    "location_type",
    "incident_zip",
    "incident_address",
    "street_name",
    "borough",
    "city",
    "status",
    "police_precinct",
    "latitude",
    "longitude",
    "resolution_description"
]

df = df[columns_to_keep]

print(df.shape)

# Convert date columns
df["created_date"] = pd.to_datetime(df["created_date"])
df["closed_date"] = pd.to_datetime(df["closed_date"])

# Convert latitude and longitude to numeric
df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")

# Check data types
print(df.dtypes)

# Check missing values
missing = df.isnull().sum()

# Calculate missing percentage
missing_percentage = (missing / len(df)) * 100

# Create summary table
missing_summary = pd.DataFrame({
    "Missing Values": missing,
    "Missing %": missing_percentage
})

print(missing_summary)

# Feature Engineering
df["year"] = df["created_date"].dt.year
df["month"] = df["created_date"].dt.month
df["day"] = df["created_date"].dt.day
df["weekday"] = df["created_date"].dt.weekday
df["hour"] = df["created_date"].dt.hour

# Resolution time (hours)
df["resolution_time_hour"] = (
    df["closed_date"] - df["created_date"]
).dt.total_seconds() / 3600

print(df.head())
print(df.shape)

# Create cleaned folder if it doesn't exist
os.makedirs(os.path.dirname(CLEAN_FILE), exist_ok=True)

# Save cleaned dataset
df.to_csv(CLEAN_FILE, index=False)

print("✅ Cleaned dataset saved successfully!")