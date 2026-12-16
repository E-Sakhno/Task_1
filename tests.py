import pytest
from bun import Bun
from ingredient import Ingredient
import ingredient_types


class TestBun:
    @pytest.mark.parametrize("name", ["Кириллица", "Latin", "Имя с 123", " ", ""])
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
    
    @pytest.mark.parametrize("ingredient_type", [ingredient_types.INGREDIENT_TYPE_FILLING, ingredient_types.INGREDIENT_TYPE_SAUCE])
    def test_get_type_returns_type(self, ingredient_type):
        ingredient = Ingredient(ingredient_type, "Сыр", 10)
        assert ingredient.get_type() == ingredient_type

    @pytest.mark.parametrize("name", ["Кириллица", "Latin", "Имя c 123", " ", ""])
    def test_get_name_returns_name(self, name):
        ingredient = Ingredient(ingredient_types.INGREDIENT_TYPE_FILLING, name, 10)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("price", [10, 10000000, 0, -5, 1.5])
    def test_get_price_returns_price(self, price):
        ingredient = Ingredient(ingredient_types.INGREDIENT_TYPE_SAUCE, "Сыр", price)
        assert ingredient.get_price() == price


class TestDatabase:
    pass
