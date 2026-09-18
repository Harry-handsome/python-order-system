from customer import Customer
from waiter import Waiter


def test_init_stores_attributes():
    customer = Customer("Amy", "0912345678", "Taipei")
    assert customer.name == "Amy"
    assert customer.phoneNum == "0912345678"
    assert customer.address == "Taipei"


def test_change_to_orderlist():
    customer = Customer("Amy", "0912345678", "Taipei")
    order_items = ["french fries", "2", "milk", "3"]
    assert customer.change_to_orderlist(order_items) == {"french fries": 2, "milk": 3}


def test_call_waiter_order_flow(monkeypatch, capsys):
    customer = Customer("Amy", "0912345678", "Taipei")
    waiter = Waiter()
    answers = iter(["order", "french fries,2,milk,3"])
    monkeypatch.setattr("builtins.input", lambda: next(answers))
    call = customer.callWaiter(waiter=waiter)
    captured = capsys.readouterr()
    assert call == "quit"
    assert "總共360元" in captured.out.replace(" ", "")


def test_call_waiter_quit(monkeypatch):
    customer = Customer("Amy", "0912345678", "Taipei")
    waiter = Waiter()
    monkeypatch.setattr("builtins.input", lambda: "quit")
    assert customer.callWaiter(waiter=waiter) == "quit"


def test_call_waiter_unknown_item_does_not_crash(monkeypatch, capsys):
    customer = Customer("Amy", "0912345678", "Taipei")
    waiter = Waiter()
    answers = iter(["order", "pizza,1"])
    monkeypatch.setattr("builtins.input", lambda: next(answers))
    result = customer.callWaiter(waiter=waiter)
    captured = capsys.readouterr()
    assert result is None
    assert "找不到品項" in captured.out
