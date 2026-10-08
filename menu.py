import sqlite3

from config import DB_PATH


class Menu:
    def __init__(self):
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
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT category, name, price, description FROM menu_items")
        cate = {}
        rows = cur.fetchall()
        conn.close()

        for category, name, price, description in rows:
            cate.setdefault(category, [])
            cate[category].append((name, price, description))
        return cate
