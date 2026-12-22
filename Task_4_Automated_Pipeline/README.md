
# Task 4: Automated Data Pipeline

## Internship
Python for Data Engineering & Automation Internship – Datheon

## Project Overview
This project implements an automated data pipeline using Python. It extracts book information from an online website, transforms the extracted data, loads it into an SQLite database, and automatically executes the pipeline on a scheduled basis.

The pipeline also maintains execution logs and sends email summary notifications after each run.

## Technologies Used
- Python 3
- Requests
- BeautifulSoup
- Pandas
- SQLAlchemy
- SQLite
- Schedule
- Logging
- SMTP (Gmail)

## Project Structure

Task_4_Automated_Pipeline/
│
├── database/
│   └── books.db
│
├── logs/
│   └── pipeline.log
│
├── data/
│
├── extractor.py
├── transformer.py
├── loader.py
├── notifier.py
├── scheduler.py
├── main.py
├── requirements.txt
└── README.md


## Pipeline Workflow

### 1. Extraction
- Scrapes book information from Books to Scrape.
- Collects book title, price, availability, and rating.
- Handles request errors and records failed pages.

### 2. Transformation
- Converts book prices into numeric values.
- Converts rating words into numeric ratings.
- Removes duplicate records.
- Handles missing values.

### 3. Loading
- Stores cleaned records in an SQLite database.
- Uses SQLAlchemy to manage database operations.
- Implements upsert functionality to prevent duplicate book records.

### 4. Scheduling
- Uses the Python Schedule library.
- Configured to execute the pipeline daily at 09:00 AM.
- Runs automatically while the scheduler process is active.

### 5. Logging
- Uses Python's logging module.
- Records pipeline execution timestamps, processing stages, and errors.
- Saves logs in `logs/pipeline.log`.

### 6. Email Notifications
- Uses Python's SMTP library and Gmail SMTP server.
- Sends an execution summary after each pipeline run.
- Reports pipeline status and record counts.
- Credentials are stored in environment variables rather than hardcoded in the source code.

## Installation

Install the required dependencies:


pip install -r requirements.txt


## Running the Pipeline

To execute the pipeline manually:

python main.py


To start the automated scheduler:

python scheduler.py

The scheduler must remain running for scheduled executions to occur.

## Environment Variables

Configure the following environment variables before running email notifications:

- `SMTP_EMAIL`
- `SMTP_APP_PASSWORD`
- `RECIPIENT_EMAIL`

Never commit actual credentials to GitHub.

## Sample Execution Results

- Books extracted: 100
- Books cleaned: 100
- Books loaded: 100
- Failed pages: 0
- Pipeline status: SUCCESS

## Conclusion

The project demonstrates an end-to-end automated data pipeline integrating web scraping, data transformation, database loading, scheduled execution, persistent logging, and automated email notifications.
