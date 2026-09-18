import sqlite3
from pathlib import Path

# import os


class Menu:
    def __init__(self):
        """
        兩種寫法皆可，但較推薦無註解的
        Path(__file__).parent
        -> __file__變數(表示目前這支程式檔案自己的路徑)
        -> Path (將檔案路徑包裝成物件)
        -> .parent (為物件屬性，表示物件的上層資料夾)
        """
        # DB_PATH = os.path.join(os.path.dirname(__file__), "Menu.db")
        DB_PATH = Path(__file__).parent / "Menu.db"
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        rows = cur.execute("SELECT name, price FROM menu_items").fetchall()
        self.prices = {name: price for name, price in rows}
        conn.close()
        # self.prices

    def price_of(self, food):
        return self.prices[food]

    def total_price(self, order):
        """order: dict of {food_name: count}"""
        return sum(self.prices[food] * count for food, count in order.items())

    def isIn_prices(self, food):

        for i in range(len(food)):
            if food[i] not in self.prices and i % 2 == 0:
                raise ValueError(f"找不到品項{food[i]}")

    def group_by_category(self):
        DB_PATH = Path(__file__).parent / "Menu.db"
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT category, name, price FROM menu_items")
        cate = {}
        rows = cur.fetchall()
        conn.close()

        for category, name, price in rows:
            cate.setdefault(category, [])
            cate[category].append((name, price))
        return cate
