import os
import sqlite3
from pathlib import Path

from flask import Flask, g, render_template


BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "inventory.db"


app = Flask(__name__)


MOCK_PRODUCTS = [
    ("Arabica Coffee Beans", 42, 20),
    ("Organic Green Tea", 14, 18),
    ("Cold Brew Bottles", 9, 12),
    ("Vanilla Syrup", 28, 10),
    ("Ceramic Travel Mugs", 6, 8),
    ("Reusable Filter Packs", 55, 25),
    ("Dark Chocolate Bars", 11, 15),
    ("Oat Milk Cartons", 19, 16),
    ("Espresso Capsules", 4, 10),
    ("Gift Box Sleeves", 33, 12),
]


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


def init_db():
    db = sqlite3.connect(DATABASE)
    try:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                reorder_level INTEGER NOT NULL
            )
            """
        )

        product_count = db.execute("SELECT COUNT(*) FROM products").fetchone()[0]
        if product_count == 0:
            db.executemany(
                """
                INSERT INTO products (name, quantity, reorder_level)
                VALUES (?, ?, ?)
                """,
                MOCK_PRODUCTS,
            )

        db.commit()
    finally:
        db.close()


@app.teardown_appcontext
def close_db(_exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


@app.route("/")
def index():
    products = get_db().execute("SELECT * FROM products").fetchall()
    low_stock_count = sum(
        1 for product in products if product["quantity"] <= product["reorder_level"]
    )
    return render_template(
        "index.html",
        products=products,
        low_stock_count=low_stock_count,
        page_title="All Inventory",
    )


@app.route("/low-stock")
def low_stock():
    products = (
        get_db()
        .execute("SELECT * FROM products WHERE quantity <= reorder_level")
        .fetchall()
    )
    return render_template(
        "low_stock.html",
        products=products,
        low_stock_count=len(products),
        page_title="Low Stock Alerts",
    )


init_db()


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
