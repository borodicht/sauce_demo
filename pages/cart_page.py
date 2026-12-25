import allure
from selenium.webdriver.support import expected_conditions as ec

from .base import BasePage, test_id
from .checkout_page import Checkout


class Cart(BasePage):
    @allure.step("Удалить товар {sku}")
    def remove(self, sku):
        self.log.info("Удаляю товар %s", sku)
        self.click(f"remove-{sku}")
        self.wait.until(ec.invisibility_of_element_located(test_id(f"remove-{sku}")))

    @allure.step("Начать оформление заказа")
    def checkout(self):
        self.log.info("Перехожу к оформлению заказа")
        self.click("checkout")
        return Checkout(self.driver)
