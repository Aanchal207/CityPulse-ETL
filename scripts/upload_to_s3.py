from pathlib import Path
import boto3

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Local files
RAW_FILE = BASE_DIR / "data" / "raw" / "sample.csv"
PROCESSED_FILE = BASE_DIR / "data" / "cleaned" / "cleaned_complaints.csv"
PARQUET_FILE = BASE_DIR / "data" / "cleaned" / "cleaned_complaints.parquet"

# AWS S3 configuration
BUCKET_NAME = "citypulse-etl-aanchal-2026"
REGION = "ap-south-1"

s3 = boto3.client("s3", region_name=REGION)


def upload_file(local_file, s3_key):
    if not local_file.exists():
        raise FileNotFoundError(f"File not found: {local_file}")

    print(f"Uploading {local_file.name} -> s3://{BUCKET_NAME}/{s3_key}")

    s3.upload_file(
        str(local_file),
        BUCKET_NAME,
        s3_key
    )

    print(f"Upload successful: {s3_key}")


# Upload raw CSV
upload_file(
    RAW_FILE,
    "raw/sample.csv"
)

# Upload cleaned CSV
upload_file(
    PROCESSED_FILE,
    "processed/cleaned_complaints.csv"
)

# Upload analytics-ready Parquet
upload_file(
    PARQUET_FILE,
    "processed-parquet/cleaned_complaints.parquet"
)

print("CityPulse CSV and Parquet files successfully uploaded to AWS S3!")
