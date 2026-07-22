# CityPulse ETL – Smart City Complaint Analytics Pipeline

CityPulse ETL is an end-to-end data engineering and analytics project built using NYC 311 Service Request data.

The project demonstrates how raw city complaint data can be extracted, transformed, validated, stored in cloud and relational systems, queried using serverless analytics, orchestrated with Apache Airflow, and visualized through an interactive Power BI dashboard.

> Note: The current implementation uses a 1,000-row sample of NYC 311 complaint data for development and demonstration.

## Project Architecture

```text
NYC Open Data API
        |
        v
Raw Complaint Data
        |
        v
Python Transformation
        |
        v
Data Validation
        |
        +---------------------+
        |                     |
        v                     v
Cleaned CSV           Parquet Conversion
        |                     |
        v                     v
PostgreSQL                Amazon S3
        |                     |
        v                     v
Power BI            AWS Glue Data Catalog
                              |
                              v
                         Amazon Athena


Apache Airflow orchestrates the automated processing workflow:

Transform -> Validate -> Convert to Parquet -> Upload to S3 -> Load to PostgreSQL

## Tech Stack

- Python
- Pandas
- Apache Airflow
- PostgreSQL
- SQLAlchemy
- AWS S3
- AWS Glue
- Amazon Athena
- Apache Parquet / PyArrow
- Power BI
- Git and GitHub

## Dataset

The project is based on NYC 311 Service Requests from NYC Open Data.

For the current development version, a sample of 1,000 complaint records is used.

The processed dataset contains fields such as:

- Complaint ID
- Created and closed timestamps
- Agency and agency name
- Complaint type and descriptor
- Borough and city
- Incident address
- Latitude and longitude
- Complaint status
- Resolution description
- Year, month, day, weekday and hour
- Resolution time

Raw and generated datasets are excluded from Git using `.gitignore`.

## ETL Workflow

### 1. Data Exploration

`notebooks/01_data_understanding.py`

Used to inspect the NYC 311 dataset, understand its schema, analyze missing values, and identify useful fields.

### 2. Data Transformation

`scripts/transform_data.py`

Transforms raw complaint data into an analytics-ready dataset.

The transformation process includes:

- Selecting relevant columns
- Cleaning text fields
- Handling missing values
- Parsing timestamps
- Creating date and time features
- Calculating complaint resolution time

### 3. Data Validation

`scripts/validate_data.py`

Performs quality checks on the transformed dataset before downstream loading.

### 4. Parquet Conversion

`scripts/convert_to_parquet.py`

Converts the cleaned CSV dataset into Apache Parquet format for more efficient analytical querying.

In testing, Athena scanned significantly less data when querying the Parquet representation compared with the CSV-based table.

### 5. AWS S3 Storage

`scripts/upload_to_s3.py`

Uploads project datasets to Amazon S3 using separate logical locations for:

- Raw data
- Processed CSV data
- Processed Parquet data

### 6. AWS Glue and Athena

AWS Glue is used to catalog the Parquet dataset stored in Amazon S3.

Amazon Athena is used for serverless SQL analytics, including:

- Complaint counts by borough
- Top complaint categories
- Agency workload analysis
- Complaint distribution by hour
- Resolution metrics

### 7. PostgreSQL

`scripts/load_to_postgres.py`

Loads the cleaned dataset into PostgreSQL for relational analytics and Power BI connectivity.

Database credentials are not hardcoded in the source code. The connection string is supplied through the `CITYPULSE_DATABASE_URL` environment variable.

### 8. Apache Airflow Orchestration

`dags/citypulse_pipeline.py`

The Airflow DAG orchestrates:

1. Transform data
2. Validate data
3. Convert cleaned data to Parquet
4. Upload datasets to Amazon S3
5. Load cleaned data into PostgreSQL

The DAG is configured for daily scheduling and avoids duplicate PostgreSQL records by replacing the development table during each full sample-data load.

## Power BI Dashboard

An interactive Power BI dashboard was developed on top of the processed complaint data.
### Dashboard Preview

![CityPulse Smart City Complaint Analytics Dashboard](docs/citypulse-dashboard.png)
### KPI Metrics

For the 1,000-row development sample:

- Total Complaints: 1,000
- Resolved Complaints: 545
- Resolution Rate: 54.50%
- Average Resolution Time: 0.92 hours

### Dashboard Visuals

The dashboard includes:

- Top Complaint Categories
- Complaints by Borough
- Complaints by Agency
- Complaints by Hour of Day
- Complaint Status Distribution
- Geographic Distribution of Complaints
- Borough slicer
- Complaint Type slicer

The slicers dynamically update KPI cards, charts, status analysis, and the geographic map.

## Key Insights from the Sample

- Brooklyn recorded the highest complaint count in the sample, followed by the Bronx.
- Noise-related complaints were among the most frequent complaint categories.
- NYPD handled the majority of complaints in the sample.
- Complaint activity was heavily concentrated around late-night hours in this sampled time window.
- 54.5% of sampled complaints were closed.
- Average resolution time among records with calculated resolution time was approximately 0.92 hours.

These findings describe the 1,000-row development sample and should not be interpreted as statistics for the complete NYC 311 dataset.

## Project Structure

```text
Cityplus-ETL/
|
|-- dags/
|   `-- citypulse_pipeline.py
|
|-- data/
|   |-- raw/
|   `-- cleaned/
|
|-- notebooks/
|   `-- 01_data_understanding.py
|
|-- scripts/
|   |-- transform_data.py
|   |-- validate_data.py
|   |-- convert_to_parquet.py
|   |-- upload_to_s3.py
|   `-- load_to_postgres.py
|
|-- .env.example
|-- .gitignore
|-- requirements.txt
`-- README.md
