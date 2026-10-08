import pytest

from menu import Menu


def test_price_of_known_item():
    menu = Menu()
    assert menu.price_of("氣泡飲") == 30


def test_total_price_single_item():
    menu = Menu()
    order = {"松露薯條": 2}
    assert menu.total_price(order) == 240


def test_total_price_multiple_items():
    menu = Menu()
    order = {"氣泡飲": 2, "冰鎮鮮乳": 1}
    assert menu.total_price(order) == 30 * 2 + 40


def test_isIn_prices_accepts_valid_order():
    menu = Menu()
    menu.isIn_prices(["松露薯條", "2", "冰鎮鮮乳", "3"])


def test_isIn_prices_rejects_unknown_item():
    menu = Menu()
    with pytest.raises(ValueError):
        menu.isIn_prices(["黃金披薩", "1"])
