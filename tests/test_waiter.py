from waiter import Waiter


def test_order():
    waiter = Waiter()
    food = {"松露薯條": 2, "冰鎮鮮乳": 3}
    assert waiter.order(food) == 360


def test_menuInfo(capsys):
    waiter = Waiter()
    waiter.menuInfo()
    captured = capsys.readouterr()
    assert "松露薯條" in captured.out
