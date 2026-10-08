import sqlite3

from config import DB_PATH

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
m = {
    "松露薯條": (120, "主餐", "手切馬鈴薯，黑松露與帕瑪森"),
    "香料薯片": (90, "主餐", "薄切現炸，佐酸奶油與細香蔥"),
    "炙燒沙朗": (300, "主餐", "21天乾式熟成，海鹽與現磨黑胡椒"),
    "氣泡飲": (30, "飲品", "手工糖漿調製，佐新鮮柑橘"),
    "鮮榨果汁": (25, "飲品", "當日現榨，依季節選果"),
    "冰鎮鮮乳": (40, "飲品", "牧場直送，低溫殺菌"),
}
# ____________將整張表清除_____________
cur.execute("DROP TABLE IF EXISTS menu_items")
cur.execute(
    "CREATE TABLE IF NOT EXISTS menu_items(id INTEGER PRIMARY KEY,name TEXT NOT NULL,price INTEGER NOT NULL, category TEXT NOT NULL, description TEXT NOT NULL)"
)

"""
____________將整張表清空_____________
cur.execute("DELETE FROM menu_items")
"""

for key, priceAndCate in m.items():
    # *priceAndCate -> * 語法可以將變數展開
    cur.execute(
        "INSERT INTO menu_items (name, price, category, description) VALUES (?, ?, ?, ?)",
        (key, *priceAndCate),
    )

conn.commit()
conn.close()
