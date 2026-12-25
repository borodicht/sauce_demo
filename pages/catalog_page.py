import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import Select

from .base import BasePage, test_id
from .cart_page import Cart


class Catalog(BasePage):
    @allure.step("Отсортировать по возрастанию цены")
    def sort_by_price(self):
        self.log.info("Сортирую по возрастанию цены")
        select = self.wait.until(ec.element_to_be_clickable(test_id("product-sort-container")))
        Select(select).select_by_value("lohi")

    @allure.step("Добавить товар {sku}")
    def add(self, sku):
        self.log.info("Добавляю товар %s", sku)
        self.click(f"add-to-cart-{sku}")
        self.wait.until(ec.visibility_of_element_located(test_id(f"remove-{sku}")))

    @allure.step("Открыть корзину")
    def cart(self):
        self.log.info("Открываю корзину")
        self.click("shopping-cart-link")
        self.wait.until(ec.url_contains("/cart.html"))
        return Cart(self.driver)

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.log.info("Выхожу из аккаунта")
        from .login_page import LoginPage

        self.wait.until(ec.element_to_be_clickable((By.ID, "react-burger-menu-btn"))).click()
        self.click("logout-sidebar-link")
        return LoginPage(self.driver)
