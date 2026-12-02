# Retail Data Engineering ETL Pipeline

A Dockerized end-to-end data engineering project that extracts raw retail sales data from CSV files, cleans and transforms the data using Python and Pandas, loads it into PostgreSQL, and performs SQL-based business analytics.

The project demonstrates core data engineering concepts, including ETL development, data quality validation, database integration, automated testing, logging, and containerization.

## Project Overview

This pipeline processes raw retail transactions and converts them into structured, analytics-ready data.

**Pipeline architecture:**

```text
Raw CSV Dataset
      |
      v
Data Extraction (Python / Pandas)
      |
      v
Data Transformation
  - Remove duplicates
  - Handle missing values
  - Validate records
  - Calculate revenue
      |
      v
PostgreSQL Database
      |
      v
SQL Analytics & Reporting
```

The pipeline is packaged with Docker to provide a reproducible execution environment.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | ETL development |
| Pandas | Data manipulation and transformation |
| PostgreSQL | Relational database |
| SQLAlchemy | Database connectivity |
| SQL | Data analysis and reporting |
| Docker | Application containerization |
| Docker Compose | Container orchestration |
| Pytest | Automated testing |
| Python Logging | Pipeline monitoring |

## Project Features

### 1. Data Extraction
- Reads raw sales transactions from CSV files.
- Loads the dataset using Pandas.
- Inspects dataset structure, columns and missing values.

### 2. Data Transformation
- Removes duplicate transaction IDs.
- Converts dates into datetime format.
- Converts numeric columns into appropriate data types.
- Handles missing unit prices using category averages.
- Removes invalid records.
- Calculates transaction revenue.

Revenue calculation:

```python
df["revenue"] = df["quantity"] * df["unit_price"]
```

### 3. Data Loading
- Connects Python to PostgreSQL using SQLAlchemy.
- Loads cleaned records into the `sales` table.
- Uses environment variables for database configuration.

### 4. Data Quality Validation
The pipeline checks:
- Duplicate transaction IDs.
- Missing values.
- Invalid prices.
- Invalid quantities.
- Total processed records.

### 5. SQL Analytics
SQL queries generate business insights, including:
- Total revenue.
- Revenue by product category.
- Monthly
