"""SQLite storage with price history and price-drop detection."""
import sqlite3
from datetime import datetime, timezone


def connect(path="prices.db"):
    conn = sqlite3.connect(path)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL, name TEXT NOT NULL, price REAL NOT NULL,
            rating INTEGER, in_stock INTEGER, scraped_at TEXT NOT NULL)"""
    )
    return conn


def save_prices(conn, products):
    """Store a scrape run and return a list of price drops vs the previous run."""
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    drops = []
    for p in products:
        row = conn.execute(
            "SELECT price FROM prices WHERE url = ? ORDER BY id DESC LIMIT 1", (p["url"],)
        ).fetchone()
        if row and p["price"] < row[0]:
            drops.append({"name": p["name"], "old_price": row[0], "new_price": p["price"]})
        conn.execute(
            "INSERT INTO prices (url, name, price, rating, in_stock, scraped_at) VALUES (?,?,?,?,?,?)",
            (p["url"], p["name"], p["price"], p["rating"], int(p["in_stock"]), now),
        )
    conn.commit()
    return drops
