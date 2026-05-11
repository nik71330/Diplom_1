import pytest

from src.burger import Burger
from tests import data


def test_set_buns_assigns_bun(mock_bun):
    burger = Burger()
    burger.set_buns(mock_bun)
    assert burger.bun is mock_bun


def test_add_ingredient_appends_to_list(mock_ingredient_sauce):
    burger = Burger()
    burger.add_ingredient(mock_ingredient_sauce)
    assert burger.ingredients == [mock_ingredient_sauce]


def test_add_ingredient_preserves_order(mock_ingredient_sauce, mock_ingredient_filling):
    burger = Burger()
    burger.add_ingredient(mock_ingredient_sauce)
    burger.add_ingredient(mock_ingredient_filling)
    assert burger.ingredients == [mock_ingredient_sauce, mock_ingredient_filling]


def test_remove_ingredient_by_index(mock_ingredient_sauce, mock_ingredient_filling):
    burger = Burger()
    burger.add_ingredient(mock_ingredient_sauce)
    burger.add_ingredient(mock_ingredient_filling)

    burger.remove_ingredient(0)
    assert burger.ingredients == [mock_ingredient_filling]


def test_remove_ingredient_invalid_index_raises(mock_ingredient_sauce):
    burger = Burger()
    burger.add_ingredient(mock_ingredient_sauce)

    with pytest.raises(IndexError):
        burger.remove_ingredient(5)


def test_move_ingredient_changes_order(mock_ingredient_sauce, mock_ingredient_filling):
    burger = Burger()
    burger.add_ingredient(mock_ingredient_sauce)
    burger.add_ingredient(mock_ingredient_filling)

    burger.move_ingredient(0, 1)
    assert burger.ingredients == [mock_ingredient_filling, mock_ingredient_sauce]


def test_get_price_sums_bun_twice_and_ingredients(mock_bun, mock_ingredient_sauce, mock_ingredient_filling):
    burger = Burger()
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_ingredient_sauce)
    burger.add_ingredient(mock_ingredient_filling)

    expected = data.BUN_PRICE * 2 + data.SAUCE_PRICE + data.FILLING_PRICE
    assert burger.get_price() == expected


def test_get_receipt_contains_bun_name(mock_bun):
    burger = Burger()
    burger.set_buns(mock_bun)
    receipt = burger.get_receipt()

    assert f"(==== {data.BUN_NAME} ====)" in receipt


def test_get_receipt_contains_sauce_line(mock_bun, mock_ingredient_sauce):
    burger = Burger()
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_ingredient_sauce)
    receipt = burger.get_receipt()

    expected_line = f"= {data.SAUCE_TYPE.lower()} {data.SAUCE_NAME} ="
    assert expected_line in receipt


def test_get_receipt_contains_filling_line(mock_bun, mock_ingredient_filling):
    burger = Burger()
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_ingredient_filling)
    receipt = burger.get_receipt()

    expected_line = f"= {data.FILLING_TYPE.lower()} {data.FILLING_NAME} ="
    assert expected_line in receipt


def test_get_receipt_contains_price(mock_bun, mock_ingredient_sauce, mock_ingredient_filling):
    burger = Burger()
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_ingredient_sauce)
    burger.add_ingredient(mock_ingredient_filling)
    receipt = burger.get_receipt()

    assert f"Price: {burger.get_price()}" in receipt


def test_get_receipt_empty_ingredients(mock_bun):
    burger = Burger()
    burger.set_buns(mock_bun)
    receipt = burger.get_receipt()

    assert f"(==== {data.BUN_NAME} ====)" in receipt
    assert "Price:" in receipt
