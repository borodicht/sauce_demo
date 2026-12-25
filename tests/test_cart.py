import allure

from .products import BACKPACK, BACKPACK_ITEM, BIKE_LIGHT


@allure.feature("Корзина")
@allure.title("Удаление одного товара сохраняет второй")
def test_remove_item(catalog):
    catalog.add(BACKPACK)
    catalog.add(BIKE_LIGHT)
    cart = catalog.cart()
    assert len(cart.items()) == 2
    cart.remove(BIKE_LIGHT)
    assert cart.items() == [BACKPACK_ITEM]
    assert cart.text("shopping-cart-badge") == "1"
