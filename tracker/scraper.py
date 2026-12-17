"""Polite crawler: retries, rotating User-Agent, delay between requests."""
import itertools
import time

import requests

from .parser import next_page_url, parse_products

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_5) AppleWebKit/605.1.15 Version/17.0 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64; rv:121.0) Gecko/20100101 Firefox/121.0",
]
_agents = itertools.cycle(USER_AGENTS)


def fetch(session, url, retries=3, delay=1.0):
    """GET a URL, retrying with backoff. Raises after the last failed attempt."""
    for attempt in range(1, retries + 1):
        try:
            resp = session.get(url, headers={"User-Agent": next(_agents)}, timeout=15)
            resp.raise_for_status()
            resp.encoding = 'utf-8'
            return resp.text
        except requests.RequestException:
            if attempt == retries:
                raise
            time.sleep(delay * attempt)


def crawl(start_url, max_pages=5, delay=1.0, session=None):
    """Follow pagination from start_url and return all products found."""
    session = session or requests.Session()
    url, products = start_url, []
    for _ in range(max_pages):
        if not url:
            break
        html = fetch(session, url, delay=delay)
        products.extend(parse_products(html, url))
        url = next_page_url(html, url)
        time.sleep(delay)
    return products

