from waiter import Waiter


def test_order():
    waiter = Waiter()
    food = {"french fries": 2, "milk": 3}
    assert waiter.order(food) == 360


def test_menuInfo(capsys):
    waiter = Waiter()
    waiter.menuInfo()
    captured = capsys.readouterr()
    assert "french fries" in captured.out
