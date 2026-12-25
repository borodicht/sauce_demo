import allure


@allure.feature("Каталог")
@allure.title("Сортировка по цене сохраняет все товары")
def test_price_sort(catalog):
    original = catalog.items()
    assert len({amount for _, amount in original}) > 1
    catalog.sort_by_price()
    assert catalog.items() == sorted(original, key=lambda item: item[1])
