from decimal import Decimal

import allure
import pytest

from .products import BACKPACK, BACKPACK_ITEM


@pytest.mark.e2e
@allure.feature("Оформление заказа")
@allure.title("Покупка рюкзака от входа до подтверждения заказа")
def test_purchase(catalog):
    catalog.add(BACKPACK)
    cart = catalog.cart()
    assert cart.items() == [BACKPACK_ITEM]
    overview = cart.checkout().review("Anna", "Smith", "10001")
    assert overview.items() == [BACKPACK_ITEM]
    subtotal, tax, total = overview.totals()
    assert subtotal == BACKPACK_ITEM[1]
    assert tax == Decimal("2.40")
    assert total == subtotal + tax
    assert overview.finish() == "Thank you for your order!"
