import pytest

from menu import Menu


def test_price_of_known_item():
    menu = Menu()
    assert menu.price_of("soda") == 30


def test_total_price_single_item():
    menu = Menu()
    order = {"french fries": 2}
    assert menu.total_price(order) == 240


def test_total_price_multiple_items():
    menu = Menu()
    order = {"soda": 2, "milk": 1}
    assert menu.total_price(order) == 30 * 2 + 40


def test_isIn_prices_accepts_valid_order():
    menu = Menu()
    menu.isIn_prices(["french fries", "2", "milk", "3"])


def test_isIn_prices_rejects_unknown_item():
    menu = Menu()
    with pytest.raises(ValueError):
        menu.isIn_prices(["pizza", "1"])
