"""
Общие тестовые данные.
Используются как в фикстурах (conftest.py), так и в тестах,
чтобы не дублировать значения и не нарушать связность тестов и фикстур.
"""

# --- Данные для булочки ---
BUN_NAME = "Sesame Bun"
BUN_PRICE = 2.5

# --- Данные для ингредиента-соуса ---
SAUCE_TYPE = "SAUCE"
SAUCE_NAME = "BBQ"
SAUCE_PRICE = 1.0

# --- Данные для ингредиента-начинки ---
FILLING_TYPE = "FILLING"
FILLING_NAME = "Beef"
FILLING_PRICE = 3.0

# --- Ожидаемое количество объектов в базе данных ---
EXPECTED_BUNS_COUNT = 3
EXPECTED_INGREDIENTS_COUNT = 6
