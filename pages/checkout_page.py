import allure
from selenium.webdriver.support import expected_conditions as ec

from .base import BasePage
from .overview_page import Overview


class Checkout(BasePage):
    @allure.step("Заполнить данные покупателя")
    def submit(self, first, last, postal_code):
        self.log.info("Заполняю данные покупателя")
        self.fill("firstName", first)
        self.fill("lastName", last)
        self.fill("postalCode", postal_code)
        self.click("continue")

    def review(self, first, last, postal_code):
        self.log.info("Перехожу к проверке заказа")
        self.submit(first, last, postal_code)
        self.wait.until(ec.url_contains("/checkout-step-two.html"))
        return Overview(self.driver)
