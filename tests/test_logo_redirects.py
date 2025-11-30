import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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
        with allure.step("Ожидаем открытия новой вкладки и переключаемся"):
            WebDriverWait(driver, 10).until(lambda d: len(d.window_handles) > 1)
            driver.switch_to.window(driver.window_handles[1])

        with allure.step("Ждём, пока URL изменится с 'about:blank'"):
            WebDriverWait(driver, 10).until(lambda d: d.current_url != "about:blank")
    else:
        with allure.step("Ожидаем редиректа в том же окне"):
            WebDriverWait(driver, 10).until(lambda d: expected_url_part in d.current_url)

    with allure.step(f"Проверяем, что URL содержит '{expected_url_part}'"):
        assert expected_url_part in driver.current_url
