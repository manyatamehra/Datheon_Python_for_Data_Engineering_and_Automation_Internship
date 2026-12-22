import requests 
from bs4 import BeautifulSoup

def extract_books():

    base_url = "https://books.toscrape.com/"

    all_books = []
    failed_pages = []

    for page in range(1, 6):

        if page == 1:
            url = base_url

        else:
            url = f"{base_url}catalogue/page-{page}.html"

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

        except requests.exceptions.RequestException as error:
            print(f"Error on page{page}: {error}")
            failed_pages.append(page)
            continue

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:

            title = book.h3.a["title"]

            price = book.find(
                "p", class_="price_color"
            ).text.replace("Â", "")

            availability = book.find(
                "p", class_="instock availability"
            ).text.strip()

            rating_element = book.find(
                "p", class_="star-rating"
            )

            rating =  rating_element["class"][1]

            all_books.append({
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating
            })

    print("Total books collected:", len(all_books))
    print("Failed pages:", failed_pages)

    return {
        "books": all_books,
        "failed_pages": failed_pages
    }
    