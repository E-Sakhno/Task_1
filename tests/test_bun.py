import pytest
from praktikum.bun import Bun

from data import test_names, test_prices


class TestBun:
    @pytest.mark.parametrize("name", test_names)
    def test_get_name_return_name(self, name):
        bun = Bun(name, 0)
        assert bun.get_name() == name

    @pytest.mark.parametrize("price", test_prices)
    def test_get_price_return_price(self, price):
        bun = Bun("Имя", price)
        assert bun.get_price() == price
