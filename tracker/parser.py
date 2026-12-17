"""HTML parsing only (no network), so it is easy to unit test."""
import re
from urllib.parse import urljoin

from bs4 import BeautifulSoup

RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def parse_products(html, base_url):
    """Return a list of product dicts from one listing page."""
    soup = BeautifulSoup(html, "lxml")
    products = []
    for card in soup.select("article.product_pod"):
        link = card.select_one("h3 a")
        rating_classes = card.select_one("p.star-rating")["class"]
        rating = next((RATINGS[c] for c in rating_classes if c in RATINGS), None)
        price = float(re.sub(r"[^\d.]", "", card.select_one("p.price_color").text))
        stock = card.select_one("p.availability").get_text().lower()
        products.append(
            {
                "name": link["title"],
                "url": urljoin(base_url, link["href"]),
                "price": price,
                "rating": rating,
                "in_stock": "in stock" in stock,
            }
        )
    return products


def next_page_url(html, base_url):
    """Return the absolute URL of the next page, or None on the last page."""
    link = BeautifulSoup(html, "lxml").select_one("li.next a")
    return urljoin(base_url, link["href"]) if link else None
