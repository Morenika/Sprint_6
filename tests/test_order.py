import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage


@pytest.mark.parametrize("button_position, name, surname, address, phone, date, rent_days", [
    ("top", "Иван", "Иванов", "ул. Пушкина, д.1", "89001234567", "30.11.2025", "двое"),
    ("bottom", "Анна", "Смирнова", "пр. Ленина, д.5", "89112223344", "01.12.2025", "трое")
],
ids=["Верхняя кнопка — Иван", "Нижняя кнопка — Анна"])

@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Позитивный сценарий заказа самоката: {name}, {address}, {date}, аренда на {rent_days}")
def test_successful_order(driver, button_position, name, surname, address, phone, date, rent_days):
    main_page = MainPage(driver)
    order_page = OrderPage(driver)

    # Открыть сайт и нажать на нужную кнопку "Заказать"
    main_page.open()
    if button_position == "top":
        main_page.click_top_order_button()
    else:
        main_page.scroll_to_bottom_order_button_and_click()

    # Заполнить форму
    order_page.fill_first_form(name, surname, address, "Черкизовская", phone)
    order_page.fill_second_form(date, rent_days)

    # Проверка, что заказ оформлен
    assert order_page.is_success_message_displayed()
