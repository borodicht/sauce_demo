import allure

from .products import BACKPACK


@allure.feature("Оформление заказа")
@allure.title("Без почтового индекса продолжить нельзя")
def test_required_postal_code(catalog):
    catalog.add(BACKPACK)
    checkout = catalog.cart().checkout()
    checkout.submit("Anna", "Smith", "")
    assert checkout.text("error") == "Error: Postal Code is required"
