import pytest
from unittest.mock import Mock

from praktikum.burger import Burger
from data import test_burger_prices, test_burger_receipt
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE

class TestBurger:

    def test_set_buns_sets_bun(self):
        burger = Burger()
        bun = Mock()

        burger.set_buns(bun)

        assert burger.bun == bun

    def test_add_ingredient_adds_ingredient(self):
        burger = Burger()
        ingredient = Mock()

        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]

    def test_remove_ingredient_removes_ingredient(self):
        burger = Burger()
        ingredient_1 = Mock()
        ingredient_2 = Mock()
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)

        burger.remove_ingredient(0)

        assert burger.ingredients == [ingredient_2]

    def test_move_ingredient_moves_ingredient(self):
        burger = Burger()
        ingredient_1 = Mock()
        ingredient_2 = Mock()
        ingredient_3 = Mock()
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)
        burger.add_ingredient(ingredient_3)

        burger.move_ingredient(0, 2)

        assert burger.ingredients == [ingredient_2, ingredient_3, ingredient_1]

    @pytest.mark.parametrize("bun_price, ingredient_prices", test_burger_prices)
    def test_get_price_returns_correct_price(self, bun_price, ingredient_prices):
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)
        expected_price = 2 * bun_price

        for price in ingredient_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)
            expected_price += price

        assert burger.get_price() == expected_price

    @pytest.mark.parametrize(
        "bun_name, ingredient_name, bun_price, sauce_price", test_burger_receipt)
    def test_get_receipt_returns_correct_receipt(
        self, bun_name, ingredient_name, bun_price, sauce_price
    ):
        burger = Burger()

        bun = Mock()
        bun.get_name.return_value = bun_name
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)

        ingredient = Mock()
        ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        ingredient.get_name.return_value = ingredient_name
        ingredient.get_price.return_value = sauce_price
        burger.add_ingredient(ingredient)

        expected_receipt = (
            f"(==== {bun_name} ====)\n"
            f"= sauce {ingredient_name} =\n"
            f"(==== {bun_name} ====)\n"
            "\n"
            f"Price: {bun_price * 2 + sauce_price}"
        )

        assert burger.get_receipt() == expected_receipt
