import allure
from selenium.webdriver.support import expected_conditions as ec

from .base import BasePage, test_id
from .catalog_page import Catalog


class LoginPage(BasePage):
    def form_visible(self):
        self.log.info("Проверяю видимость формы входа")
        return self.wait.until(ec.visibility_of_element_located(test_id("login-button"))).is_displayed()

    def login(self, username, password):
        self.log.info("Открываю магазин и выполняю вход")
        with allure.step("Войти в магазин"):
            self.driver.get("https://www.saucedemo.com/")
            self.fill("username", username)
            self.fill("password", password)
            self.click("login-button")
            self.wait.until(ec.url_contains("/inventory.html"))
            return Catalog(self.driver)
