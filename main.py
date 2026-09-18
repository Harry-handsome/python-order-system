import customer
from waiter import Waiter


def main():
    w = Waiter()
    consumer = customer.Customer("測試客戶", "0900000000", "台北市中正區")
    while True:
        call = consumer.callWaiter(waiter=w)
        if call == "quit":
            break


if __name__ == "__main__":
    main()
