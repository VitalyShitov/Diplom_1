import pytest

from praktikum.bun import Bun

BUN_DATA = [
    ("black bun", 100),
    ("white bun", 200),
    ("red bun", 300),
    ("BIG KAHUNA", 999.99),
    ("", 0),
]


class TestBun:

    @pytest.mark.parametrize("name, price", BUN_DATA, ids=[f"{n}_{p}" for n, p in BUN_DATA])
    def test_get_name_returns_name(self, name, price):
        bun = Bun(name, price)
        assert bun.get_name() == name

    @pytest.mark.parametrize("name, price", BUN_DATA, ids=[f"{n}_{p}" for n, p in BUN_DATA])
    def test_get_price_returns_price(self, name, price):
        bun = Bun(name, price)
        assert bun.get_price() == price

    def test_get_name_does_not_change_state(self, bun):
        bun.get_name()
        assert bun.get_name() == "black bun"

    def test_get_price_does_not_change_state(self, bun):
        bun.get_price()
        assert bun.get_price() == 100
