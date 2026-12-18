# Relational Database Auto-Ingestion & Upsert Engine

## Project Overview

This project implements an automated database ingestion system using Python, Pandas, SQLAlchemy, and SQLite.

The system reads cleaned e-commerce data from a CSV file, creates a structured relational database table, and loads records using batch upsert operations.

It supports inserting new records and updating existing records when a primary key conflict occurs. Database transactions ensure that operations are committed only when successful and rolled back if an error occurs.

## Objectives

- Connect Python to an SQLite relational database.
- Create structured database tables with appropriate data types.
- Define primary keys to ensure record uniqueness.
- Ingest cleaned CSV data into the database.
- Implement batch insertion and upsert operations.
- Prevent duplicate records through idempotent ingestion.
- Use transaction management for data safety.
- Verify database contents using SQL queries.

## Technologies Used

- Python 3
- Pandas
- SQLAlchemy
- SQLite
- SQL

## Project Structure

Task_3_Database_Ingestion/
│
├── database/
│   └── ecommerce.db
│
├── data/
│
├── main.py
├── verify_database.py
├── requirements.txt
└── README.md

## Input Dataset

The project uses the cleaned e-commerce dataset generated in Task 2.

- Source: Task_2_Data_Cleaning/data/cleaned/cleaned_data.csv
- Total records: 29
- Total columns: 10

## Database Schema

The project creates an SQLite database named ecommerce.db containing an orders table.

| Column | Data Type | Description |
|---|---|---|
| order_id | VARCHAR | Unique order identifier (Primary Key) |
| customer_name | VARCHAR | Customer name |
| product | VARCHAR | Product name |
| category | VARCHAR | Product category |
| price | FLOAT | Product price |
| quantity | INTEGER | Quantity ordered |
| order_date | DATE | Order date |
| shipping_date | DATE | Shipping date |
| payment_method | VARCHAR | Payment method |
| customer_email | VARCHAR | Customer email |

## Implementation

### 1. Database Connection

SQLAlchemy is used to establish a connection between Python and SQLite.

### 2. Schema Creation

The orders table is created with ten columns. The order_id column is configured as the primary key.

### 3. Data Preparation

Pandas reads the cleaned CSV file and converts date columns into appropriate date objects before ingestion.

### 4. Batch Data Ingestion

Multiple records are processed together using SQLAlchemy's database execution functionality.

### 5. Upsert Functionality

SQLite's ON CONFLICT DO UPDATE operation is implemented through SQLAlchemy.

- New order IDs are inserted.
- Existing order IDs are updated.
- Primary keys are preserved.
- Duplicate records are avoided.

### 6. Transaction Safety

SQLAlchemy's engine.begin() manages database transactions.

Successful operations are committed automatically. Failed operations are rolled back.

### 7. Database Verification

The verify_database.py script executes SQL queries to check:

- Total number of records.
- Duplicate primary keys.
- Missing values.
- Database table structure.
- Sample database records.

## Testing and Results

The following tests were performed:

| Test | Result |
|---|---|
| Database connection | Successful |
| Table creation | Successful |
| Initial data ingestion | 29 records |
| Repeated ingestion | No duplicate records |
| Existing record update | Successful |
| New record insertion | Successful |
| Transaction rollback | Successful |
| Duplicate primary key check | PASS |

### Database Verification Results

- Total records: 29
- Duplicate order IDs: 0
- Missing customer names: 0
- Missing prices: 3
- Missing customer emails: 3

Missing values were preserved from the cleaned input dataset.

### Idempotency Testing

The ingestion script was executed multiple times using the same dataset.

The database consistently retained 29 records, demonstrating that repeated ingestion does not create duplicate orders.

### Upsert Testing

Two additional test operations were performed inside a transaction:

1. Updated the price of ORD001 from 45000 to 47000.
2. Inserted a new test record with ID ORD_TEST_001.

Both operations were verified successfully. The test transaction was subsequently rolled back to preserve the original database.

## Installation and Execution

1. Install dependencies
python -m pip install -r requirements.txt

2. Run the database ingestion script

python main.py

3. Run database verification

python verify_database.py

Run the commands from inside the Task_3_Database_Ingestion directory.

# Conclusion

This project demonstrates an automated relational database ingestion workflow using Python, SQLAlchemy, and SQLite.

It implements structured table creation, primary key constraints, batch ingestion, upsert operations, transaction safety, and database verification.

The project also demonstrates idempotent data ingestion by ensuring that repeatedly processing the same input does not generate duplicate records.