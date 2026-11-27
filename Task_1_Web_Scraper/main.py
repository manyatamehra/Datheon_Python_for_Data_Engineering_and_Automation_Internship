
import requests
from bs4 import BeautifulSoup
import csv

# Website URL
base_url = "https://books.toscrape.com/"

# Store scraped books and failed pages
all_books = []
failed_pages = []

# Scrape the first five pages
for page in range(1, 6):

    if page == 1:
        url = base_url
    else:
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    # Send request and handle errors
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

    except requests.exceptions.RequestException as e:
        print("Something went wrong:", e)
        failed_pages.append(page)
        continue

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books on the page
    books = soup.find_all("article", class_="product_pod")

    # Extract book titles and prices
    for book in books:
        title = book.h3.a["title"]

        price = book.find(
            "p", class_="price_color"
        ).text.replace("Â", "")

        # Store each book as a dictionary
        all_books.append({
            "title": title,
            "price": price
        })

# Display total scraped books
print("Total books collected:", len(all_books))

# Export data to CSV
with open(
    "books_data.csv",
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["title", "price"]
    )

    writer.writeheader()
    writer.writerows(all_books)

print("CSV file created successfully!")

# Final scraping report
print("Scraping completed!")
print("Total books collected:", len(all_books))
print("Failed pages:", failed_pages)
