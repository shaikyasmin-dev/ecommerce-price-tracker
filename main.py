import argparse

from tracker.db import connect, save_prices
from tracker.report import write_excel
from tracker.scraper import crawl

START = "https://books.toscrape.com/index.html"  # a site built for scraping practice


def main():
    ap = argparse.ArgumentParser(description="Track product prices over time")
    ap.add_argument("--pages", type=int, default=5)
    ap.add_argument("--db", default="prices.db")
    ap.add_argument("--out", default="report.xlsx")
    args = ap.parse_args()

    products = crawl(START, max_pages=args.pages)
    conn = connect(args.db)
    drops = save_prices(conn, products)
    write_excel(products, drops, args.out)
    print(f"Scraped {len(products)} products, {len(drops)} price drops. Report: {args.out}")
    for d in drops:
        print(f"  DROP {d['name']}: {d['old_price']} -> {d['new_price']}")


if __name__ == "__main__":
    main()
