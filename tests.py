import pytest
from bun import Bun


class TestBun:
    @pytest.mark.parametrize("name", ["Кириллица", "латиница", "Имя с цифрами", " ", ""])
    def test_get_name_return_name(self, name):
        bun = Bun(name, 0)
        assert bun.get_name() == name

    @pytest.mark.parametrize("price", [10, 10000000, 0, -5, 1.5])
    def test_get_price_return_price(self, price):
        bun = Bun("Имя", price)
        assert bun.get_price() == price


class TestBurger:
    pass


class TestIngredient:
    pass


class TestDatabase:
    pass
