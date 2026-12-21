from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
from unittest.mock import Mock


test_names = ["Кириллица", "Latin", "Имя с 123", " ", ""]
test_prices = [10, 10000000, 0, -5, 1.5]
test_ingredient_types = [INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE,]

test_burger_prices = [
    (100, []),
    (100, [50]),
    (100, [50, 30]),
    (200, [100, 50]),
]

test_burger_receipt = list(
    zip(
        ["black bun", "white bun", "red bun"],
        ["hot sauce", "sour cream", "chili sauce"],
        [100, 0, 50],
        [100, 0, 50],
    )
)


# Замокированные данные
mock_buns = [
    Mock(name="black bun", price=100),
    Mock(name="white bun", price=200),
    Mock(name="red bun", price=300)
]

mock_ingredients = [
    Mock(type=INGREDIENT_TYPE_SAUCE, name="hot sauce", price=100),
    Mock(type=INGREDIENT_TYPE_SAUCE, name="sour cream", price=200),
    Mock(type=INGREDIENT_TYPE_SAUCE, name="chili sauce", price=300),
    Mock(type=INGREDIENT_TYPE_FILLING, name="cutlet", price=100),
    Mock(type=INGREDIENT_TYPE_FILLING, name="dinosaur", price=200),
    Mock(type=INGREDIENT_TYPE_FILLING, name="sausage", price=300)
]