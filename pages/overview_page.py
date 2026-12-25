import allure

from .base import BasePage, price


class Overview(BasePage):
    def totals(self):
        self.log.info("Получаю стоимость товаров, налог и итог")
        return tuple(price(self.text(key)) for key in ("subtotal-label", "tax-label", "total-label"))

    @allure.step("Подтвердить заказ")
    def finish(self):
        self.log.info("Подтверждаю заказ")
        self.click("finish")
        return self.text("complete-header")
