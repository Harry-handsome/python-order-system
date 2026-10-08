# 訂餐系統修改前後對照與錯誤教學

這份文件記錄 `order/` 資料夾從最初無法執行,到可以完整跑起來、並通過 pytest 測試的過程。每個檔案的原始版本備份在同資料夾的 `*.py.bak`。

---

## 1. `menu.py`

**改之前**
```python
class menu:
    def __init__(self,food,count):
        self.food = {"french fries":120, "potato chips":90, ...}
        self.count = count

    def totalPrice(self):
        items = self.food
        quantity = self.count
        return f"總共是{self.get(items) * quantity}"
```

**錯在哪裡**
1. **類別名稱 `menu` 跟檔名(模組名)`menu.py` 完全相同。** 在別的檔案 `import menu` 之後,`menu` 這個名字指向的是整個模組,不是類別本身。原本的呼叫方式 `menu(items, count)` 因此會噴 `TypeError: 'module' object is not callable`。
2. **建構子收了 `food` 參數卻完全沒使用**,直接寫死一個字典——收了用不到的參數,代表類別的設計跟建構子簽名對不上。
3. **`self.get(items)` 呼叫了一個不存在的方法。** 這是把「用 `dict.get(key)` 查一筆」跟「呼叫物件自己的方法」搞混了,`menu` 類別裡根本沒有 `get` 這個方法,執行到這行會噴 `AttributeError`。

**改之後**
```python
class Menu:
    def __init__(self):
        self.prices = {"french fries": 120, "potato chips": 90, ...}

    def price_of(self, food):
        return self.prices[food]

    def total_price(self, order):
        """order: dict of {food_name: count}"""
        return sum(self.prices[food] * count for food, count in order.items())
```
設計決定:`Menu` 代表**整份菜單目錄**,不綁定任何一筆訂單;`total_price` 改成接收一份「訂單明細」dict。類別改名為大寫 `Menu`,避免再跟模組名稱衝突。

---

## 2. `waiter.py`

**改之前**
```python
class waiter:
    def __init__(self):
        print("what can I help you?")

    def order(self, items, count):
        od = menu(items, count)
        od.totalPrice()
```

**錯在哪裡**
1. 跟 `menu` 一樣的「類別名稱 = 模組名稱」問題。
2. `od.totalPrice()` 的回傳值**被直接丟掉**,呼叫端完全拿不到總價。
3. `order(self, items, count)` 收兩個分開的參數,但新版 `Menu.total_price` 要吃的是一份 dict——參數形狀對不上。

**改之後**
```python
class Waiter:
    def order(self, order_items):
        order = menu.Menu()
        return order.total_price(order_items)
```
改成收一份完整的 order dict(可以同時點多種品項),並且把結果 `return` 出去。

---

## 3. `customer.py`

**改之前**
```python
class customer:
    def __init__(self, name, phoneNum, address):
        pass

    def callWaiter(self, help):
        return waiter()
```

**錯在哪裡**
1. `__init__` 收了 `name`/`phoneNum`/`address` 三個參數,但 `pass` 什麼都沒存——建立出來的物件完全沒有這些資訊。
2. `waiter()` 一樣是模組 vs 類別的問題。

**中間走過的彎路(值得記住的教訓)**

- 第一版用 `list(input())` 想把使用者輸入拆成「食物、數量」清單,但 `list("french fries,2")` 拆出來的是**一個一個字元**,不是「詞」。之後改成 `input().split(",")` 才是對的拆法。
- 拆解成 dict 的迴圈一開始寫 `for i in range(len(order_items))`,搭配 `if type(order_items[i]) == str` 想篩出食物名稱——但 `.split(",")` 出來的所有元素**都是字串**(包含代表數量的 `"2"`),這個型別判斷永遠成立,篩不出任何東西,而且逐一走訪每個 index 也對不上「食物、數量」成對出現的結構。正確作法是 `range(0, len(order_items), 2)`,一次跳兩格,直接按位置配對。
- 數量從字串轉出來後忘記轉型,`order_dict[food] = order_items[i+1]` 存進去的是字串 `"2"` 不是整數 `2`。這個錯**不會讓程式當機**,而是讓 `120 * "2"` 這種運算默默地把字串重複 120 次,產生一個完全錯誤但「看起來有跑」的結果——比直接報錯更危險。要用 `int(...)` 轉型。
- 方法呼叫也試錯了兩次:先寫成 `order_items.change_to_orderlistz()`(打錯字,而且呼叫對象是 list 不是 self),後來才改成正確的 `self.change_to_orderlist(order_items)`——類別內呼叫自己的另一個方法,要用 `self.方法名(參數)`,不是把方法名接在資料變數後面呼叫。

**改之後(目前版本)**
```python
class Customer:
    def __init__(self, name, phoneNum, address):
        self.name = name
        self.phoneNum = phoneNum
        self.address = address

    def callWaiter(self):
        waiter = Waiter()
        ans = input()
        if ans == "list":
            return waiter.menuInfo()
        elif ans == "quit":
            return ans
        elif ans == "order":
            order = input().split(",")
            order_items = self.change_to_orderlist(order)
            ...
            print(f"這樣總共{waiter.order(order_items)}元~")
            return "quit"

    def change_to_orderlist(self, order_items):
        order_dict = {}
        for i in range(0, len(order_items), 2):
            order_dict[order_items[i]] = int(order_items[i + 1])
        return order_dict
```
把「跟使用者要輸入」(`callWaiter`)跟「把字串轉成 order dict 的純邏輯」(`change_to_orderlist`)拆成兩個方法,是這次很關鍵的一步——後者不碰 `input()`/`print()`,可以直接單元測試,不用假造鍵盤輸入。

---

## 4. `main.py`

**改之前**
```python
def main():
    def __init__(self):
        self.consumer = customer()
        self.waiter = waiter()
        self.menu = menu()
```

**錯在哪裡**
- `__init__` 被定義在 `main()` 函式**裡面**,變成一個從來沒被呼叫的巢狀函式(死碼)。`main()` 執行時只是「定義」了這個函式,不會執行它裡面任何一行。
- `self` 在這裡沒有意義——`main()` 不是任何類別的方法,`__init__` 這個名字/慣例是給類別建構子用的。
- `customer()`、`waiter()`、`menu()` 又是同一種模組 vs 類別的問題。

**改之後**
```python
import customer


def main():
    consumer = customer.Customer("測試客戶", "0900000000", "台北市中正區")
    while True:
        call = consumer.callWaiter()
        if call == "quit":
            break


if __name__ == "__main__":
    main()
```
把程式碼直接攤平寫在 `main()` 裡(不再包一層函式定義),而且發現:因為 `Customer.callWaiter()` 內部已經會建立 `Waiter`,`main()` 不需要再自己 import/建立 `waiter`、`menu`。

---

## 5. 測試(`test_menu.py` / `test_waiter.py` / `test_customer.py`)

寫測試時也踩了一個坑,值得記錄:第一版 `test_call_waiter` 用
```python
monkeypatch.setattr("builtins.input", lambda: "french fries,2,milk,3")
```
假造 `input()`,但這個假函式**不管被呼叫幾次,永遠回傳同一個字串**。後來 `callWaiter` 改寫成要問兩次不同意義的輸入(先問指令,再問餐點)之後,這個測試就跟著壞掉——**這是測試綁死在舊版介面上的問題,不是程式碼變差了**。修法是讓假輸入依序回傳不同值:
```python
answers = iter(["order", "french fries,2,milk,3"])
monkeypatch.setattr("builtins.input", lambda: next(answers))
```

---

## 核心觀念總結

| 觀念 | 說明 |
|---|---|
| 模組 vs 類別同名 | `import X` 拿到的是模組,類別要用 `X.類別名()` 或 `from X import 類別名` 才能正確呼叫。類別名建議用大寫開頭(`Menu`、`Waiter`、`Customer`)跟模組名(小寫檔名)區分。 |
| 參數要嘛用,要嘛別收 | 建構子收了卻沒存/沒用的參數,是設計跟實作對不上的警訊。 |
| 型別要對得上 | `"2"`(字串)乘法不會報錯但結果是錯的(字串重複),務必轉成 `int` 才能做數學運算。 |
| 拆分 I/O 與純邏輯 | 會呼叫 `input()`/`print()` 的函式很難自動測試;把「純計算/純轉換」邏輯拆成獨立方法,才能不靠假造輸入直接測試。 |
| 測試要跟著介面一起演化 | 程式介面變了,綁死在舊介面上的測試會壞掉——這是測試該更新,不代表程式碼退步。 |
