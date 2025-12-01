import pytest
import allure
from pages.main_page import MainPage


@allure.title("Проверка редиректа по логотипу: {click_method}")
@allure.description("""
Тест проверяет, что при клике по логотипу происходит переход на нужную страницу.
- Для Самоката: редирект в том же окне.
- Для Яндекса: переход в новом окне на dzen.ru.
""")
@pytest.mark.parametrize("click_method, expects_new_tab, expected_url_part", [
    ("click_logo_scooter", False, "qa-scooter.praktikum-services.ru"),
    ("click_logo_yandex", True, "dzen.ru"),
])
def test_logo_redirects(driver, click_method, expects_new_tab, expected_url_part):
    page = MainPage(driver)

    with allure.step("Открываем главную страницу"):
        page.open()

    with allure.step("Принимаем cookies"):
        page.accept_cookies()

    with allure.step(f"Кликаем по логотипу через метод: {click_method}"):
        getattr(page, click_method)()

    if expects_new_tab:
        page.switch_to_yandex_tab()
    else:
        with allure.step("Ожидаем редиректа в том же окне"):
            page.wait_until_url_contains(expected_url_part)

    with allure.step(f"Проверяем, что URL содержит '{expected_url_part}'"):
        assert expected_url_part in driver.current_url
