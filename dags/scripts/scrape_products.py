import requests
from bs4 import BeautifulSoup
import re

URL = "https://books.toscrape.com/catalogue/page-1.html"


def scrape_products():
    response = requests.get(URL, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    products = []
    for article in soup.select("article.product_pod"):

        title = article.h3.a["title"].strip()

        price_text = article.select_one(".price_color").text.strip()

        price_text = re.sub(r"[^\d.,]", "", price_text)

        price_text = price_text.replace(",", "")
        price_gbp = float(price_text)

        availability = article.select_one(".availability").text.strip()

        products.append({
            "title": title,
            "price_gbp": price_gbp,
            "availability": availability,
            "category": "books"
        })

    return products


if __name__ == "__main__":
    print(scrape_products())
