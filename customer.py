from menu import Menu


class Customer:
    def __init__(self, name, phoneNum, address):
        self.name = name
        self.phoneNum = phoneNum
        self.address = address

    def callWaiter(self, waiter):
        ans = input()

        # 看菜單
        if ans == "list":
            return waiter.menuInfo()
        # 結束點餐
        elif ans == "quit":
            return ans
        # 點餐
        elif ans == "order":
            print('請輸入你想要的餐點(單行以","分割)')
            order = input().split(",")
            try:
                Menu().isIn_prices(order)
            except ValueError as e:
                print(e)
                return None

            order_items = self.change_to_orderlist(order)

            print("以下是您的餐點~~")
            print("_" * 25)
            # 印出訂單明細
            for item, count in order_items.items():
                print(f"|{item:<12}:{count:>9}份|")

            # 回傳訂單總額
            print(f"|這樣總共{waiter.order(order_items):>14}元|")
            print("_" * 25)
            return "quit"

    def change_to_orderlist(self, order_items):
        order_dict = {}

        for i in range(0, len(order_items), 2):
            order_dict[order_items[i]] = int(order_items[i + 1])

        return order_dict
