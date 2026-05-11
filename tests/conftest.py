import os
import sys
from unittest.mock import Mock

import pytest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from tests import data


@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_price.return_value = data.BUN_PRICE
    bun.get_name.return_value = data.BUN_NAME
    return bun


@pytest.fixture
def mock_ingredient_sauce():
    ing = Mock()
    ing.get_price.return_value = data.SAUCE_PRICE
    ing.get_name.return_value = data.SAUCE_NAME
    ing.get_type.return_value = data.SAUCE_TYPE
    return ing


@pytest.fixture
def mock_ingredient_filling():
    ing = Mock()
    ing.get_price.return_value = data.FILLING_PRICE
    ing.get_name.return_value = data.FILLING_NAME
    ing.get_type.return_value = data.FILLING_TYPE
    return ing
