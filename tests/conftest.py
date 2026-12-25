from pathlib import Path

import allure
import pytest
from dotenv import dotenv_values
from selenium import webdriver
from selenium.common.exceptions import WebDriverException

from pages.login_page import LoginPage


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", help="Показать окно Chrome")


@pytest.fixture(scope="session")
def credentials():
    config = dotenv_values(Path(__file__).resolve().parents[1] / ".env")
    keys = ("SAUCE_USERNAME", "SAUCE_PASSWORD")
    if not all(config.get(key) for key in keys):
        raise pytest.UsageError("Заполните SAUCE_USERNAME и SAUCE_PASSWORD в .env")
    return tuple(config[key] for key in keys)


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if not request.config.getoption("--headed"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    with webdriver.Chrome(options=options) as browser:
        browser.set_page_load_timeout(30)
        yield browser


@pytest.fixture
def catalog(driver, credentials):
    return LoginPage(driver).login(*credentials)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    report = (yield).get_result()
    browser = item.funcargs.get("driver")
    if report.failed and browser and report.when in ("setup", "call"):
        try:
            allure.attach(browser.get_screenshot_as_png(), "Ошибка", allure.attachment_type.PNG)
        except WebDriverException:
            pass  # Сохраняем исходную ошибку, если браузер уже недоступен.
