import os

from flask import Flask, redirect, render_template, request, session, url_for

import menu

app = Flask(__name__)

# 透過os.environ.get("亂數變數名稱","沒有亂數變數則創建") 讀取亂數密鑰
# 目前亂數為開發預設值，正式開發必須由環境變數提供
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-do-not-use-in-production")


@app.route("/")
def home():
    # 抓取資料庫中的菜單
    menu_data = menu.Menu().group_by_category()
    # render_templates("欲顯示的html",html中使用資料集名稱=欲塞入的資料庫變數)
    return render_template("home.html", menu_data=menu_data)


@app.route("/order", methods=["POST"])
def order():
    # 創建訂單
    order_items = {}
    # 先建立實例再使用方法 menu.Menu(), 不然self會抓不到物件
    menu_obj = menu.Menu()

    # 遍歷訂單的名稱跟數量
    for name, value in request.form.items():
        try:
            count = int(value)
            if count <= 0 or name not in menu_obj.prices:
                continue
            order_items[name] = count
        except ValueError:
            print("請檢查輸入內容")

    # 將 order_items 存進session (瀏覽器cookie可暫時存取)
    session["order"] = order_items

    # 訂單轉接器(避免每次重新送出表單就多送一筆訂單的問題)
    return redirect(url_for("result"), code=303)


@app.route("/result")
def result():
    """顯示帳單結果，本路由為PRG模式的GET端，重新整理不會重複送單"""

    # 創建實例以利後面計算總價
    menu_obj = menu.Menu()

    # 取出之前存放在cookie中的訂單
    # session.get("order",{})
    # 給預設空字典：使用者可能沒點餐就直接打網址進來，這時會拿到 None 會讓total_price 崩潰
    order_items = session.get("order", {})

    # 透過session轉接過的訂單內容計算總金額
    total = menu_obj.total_price(order_items)
    return render_template("order.html", order_items=order_items, total=total)


if __name__ == "__main__":
    app.run(debug=True)
