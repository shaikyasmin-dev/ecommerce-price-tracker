from tracker.db import connect, save_prices
from tracker.parser import next_page_url, parse_products
from tracker.report import clean, write_excel

HTML = """
<ol><li><article class="product_pod">
<h3><a href="catalogue/light-in-the-attic_1000/index.html" title="A Light in the Attic">A Light in ...</a></h3>
<p class="star-rating Three"></p>
<div class="product_price"><p class="price_color">£51.77</p>
<p class="instock availability"><i></i> In stock </p></div></article></li>
<li><article class="product_pod">
<h3><a href="catalogue/tipping-the-velvet_999/index.html" title="Tipping the Velvet">Tipping ...</a></h3>
<p class="star-rating One"></p>
<div class="product_price"><p class="price_color">Â£53.74</p>
<p class="instock availability">Out of stock</p></div></article></li></ol>
<ul class="pager"><li class="next"><a href="catalogue/page-2.html">next</a></li></ul>
"""
BASE = "https://books.toscrape.com/index.html"


def test_parse_products():
    items = parse_products(HTML, BASE)
    assert len(items) == 2
    assert items[0] == {
        "name": "A Light in the Attic",
        "url": "https://books.toscrape.com/catalogue/light-in-the-attic_1000/index.html",
        "price": 51.77,
        "rating": 3,
        "in_stock": True,
    }
    assert items[1]["price"] == 53.74 and items[1]["in_stock"] is False


def test_next_page():
    assert next_page_url(HTML, BASE) == "https://books.toscrape.com/catalogue/page-2.html"
    assert next_page_url("<html></html>", BASE) is None


def test_price_drop_detected():
    conn = connect(":memory:")
    items = parse_products(HTML, BASE)
    assert save_prices(conn, items) == []
    items[0]["price"] = 40.00
    drops = save_prices(conn, items)
    assert drops == [{"name": "A Light in the Attic", "old_price": 51.77, "new_price": 40.0}]


def test_clean_removes_duplicates_and_report(tmp_path):
    items = parse_products(HTML, BASE)
    assert len(clean(items + items)) == 2
    assert write_excel(items, [], str(tmp_path / "r.xlsx"))
