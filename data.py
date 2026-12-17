import ingredient_types

test_names = ["Кириллица", "Latin", "Имя с 123", " ", ""]
test_prices = [10, 10000000, 0, -5, 1.5]
test_ingredient_types = [ingredient_types.INGREDIENT_TYPE_FILLING, ingredient_types.INGREDIENT_TYPE_SAUCE,]

test_burger_prices = [
    (100, []),
    (100, [50]),
    (100, [50, 30]),
    (200, [100, 50]),
]
