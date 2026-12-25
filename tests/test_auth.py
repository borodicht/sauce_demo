import allure


@allure.feature("Авторизация")
@allure.title("После выхода снова доступна форма входа")
def test_logout(catalog):
    assert catalog.text("title") == "Products"
    login = catalog.logout()
    assert login.form_visible()
