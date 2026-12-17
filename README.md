# E-Commerce Price Tracker

Scrapes product name, price, rating and stock status from a store, saves every run
to SQLite, detects price drops between runs, and writes an Excel report.

Target: https://books.toscrape.com (a site made for scraping practice).

## Features
- BeautifulSoup + CSS selectors for parsing, pagination handling
- Retry with backoff, rotating User-Agent, delay between requests
- SQLite price history and price-drop detection
- Pandas/NumPy cleaning (duplicates, summary stats) and Excel export
- Unit tests for parser, database and report

## Run
```bash
pip install -r requirements.txt
python main.py --pages 5      # run again later to see price drops
pytest
```
