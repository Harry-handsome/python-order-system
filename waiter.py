import menu


class Waiter:
    def __init__(self):
        print("what can I help you?")

    def order(self, order_items):
        order = menu.Menu()
        return order.total_price(order_items)

    def menuInfo(self):

        men = menu.Menu().group_by_category()

        print("_________________________")

        for cate, food_Price_description in men.items():
            print(f"|{cate:^23}|")
            for food, price, description in food_Price_description:
                print(f"|{food:16} 1/${price:3}|")

        print("_________________________")

        # 印出範例
        # print("________________________")
        # print("|     MAIN COURSES     |")
        # print("|french fries   1/$120 |")
        # print("|potato chips   1/$90  |")
        # print("|Sirloin steak  1/$300 |")
        # print("|     BEVERAGES        |")
        # print("|soda           1/$30  |")
        # print("|juice          1/$25  |")
        # print("|milk           1/$40  |")
        # print("________________________")
