import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "Menu.db"
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
m = {
    "french fries": (120, "Main Course"),
    "potato chips": (90, "Main Course"),
    "Sirloin steak": (300, "Main Course"),
    "soda": (30, "Drink"),
    "juice": (25, "Drink"),
    "milk": (40, "Drink"),
}
# ____________將整張表清除_____________
cur.execute("DROP TABLE IF EXISTS menu_items")
cur.execute(
    "CREATE TABLE IF NOT EXISTS menu_items(id INTEGER PRIMARY KEY,name TEXT NOT NULL,price INTEGER NOT NULL, category TEXT NOT NULL)"
)

"""
____________將整張表清空_____________
cur.execute("DELETE FROM menu_items")
"""

for key, priceAndCate in m.items():
    # *priceAndCate -> * 語法可以將變數展開
    cur.execute(
        "INSERT INTO menu_items (name, price, category) VALUES (?, ?, ?)",
        (key, *priceAndCate),
    )

conn.commit()
conn.close()
