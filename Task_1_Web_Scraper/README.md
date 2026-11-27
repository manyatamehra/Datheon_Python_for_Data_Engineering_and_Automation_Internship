Python Web Scraper – Books to Scrape

Project Overview

This project is a Python-based web scraper that extracts book titles and prices from [Books to Scrape](https://books.toscrape.com/).

The scraper collects data from five pages (100 books) and exports the extracted information into a CSV file for easy access and analysis.

Technologies Used
- Python
- Requests – to send HTTP requests and retrieve website content.
- BeautifulSoup – to parse HTML and extract book information.
- CSV – to store the extracted data in a structured format.

Features
- Scrapes book titles and prices.
- Collects data from five website pages.
- Stores extracted records in a list of dictionaries.
- Cleans unwanted text encoding characters from prices.
- Handles request errors and tracks failed pages.
- Exports the collected data into a CSV file.

Project Structure
Task_1_Web_Scraper/
├── main.py
├── books_data.csv
├── requirements.txt
└── README.md


 Installation and Usage

1. Clone or download this repository.
2. Install the required libraries:

pip install -r requirements.txt

3. Run the scraper:
python main.py

4. The scraped data will be saved in `books_data.csv`.

Output
The scraper successfully collected 100 book records from five pages, with no failed page requests during the test run.

The CSV file contains two columns:
- title
- price

 Learning Outcomes
Through this project, I practiced:
- Sending HTTP requests using Python.
- Parsing HTML with BeautifulSoup.
- Extracting structured information from web pages.
- Working with lists and dictionaries.
- Handling exceptions using try-except.
- Exporting data into CSV files.