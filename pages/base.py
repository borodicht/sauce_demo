import logging
from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


def test_id(name):
    return By.CSS_SELECTOR, f'[data-test="{name}"]'


def price(text):
    return Decimal(text.split("$")[-1])


class BasePage:
    def __init__(self, driver):
        self.log = logging.getLogger(f"pages.{type(self).__name__}")
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self, name):
        self.log.info("Нажимаю %s", name)
        self.wait.until(ec.element_to_be_clickable(test_id(name))).click()

    def fill(self, name, value):
        self.log.info("Заполняю поле %s", name)
        field = self.wait.until(ec.visibility_of_element_located(test_id(name)))
        field.clear()
        field.send_keys(value)

    def text(self, name):
        self.log.info("Читаю текст %s", name)
        return self.wait.until(ec.visibility_of_element_located(test_id(name))).text

    def items(self):
        self.log.info("Получаю список товаров и цены")
        rows = self.wait.until(ec.visibility_of_all_elements_located(test_id("inventory-item")))
        return [
            (row.find_element(*test_id("inventory-item-name")).text,
             price(row.find_element(*test_id("inventory-item-price")).text))
            for row in rows
        ]
