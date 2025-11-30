from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
from locators.order_page_locators import OrderPageLocators


class OrderPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Заполняем первую форму заказа: {name} {surname}, {address}, станция: {station}, телефон: {phone}")
    def fill_first_form(self, name, surname, address, station, phone):
        self.driver.find_element(By.XPATH, OrderPageLocators.FIRST_NAME).send_keys(name)
        self.driver.find_element(By.XPATH, OrderPageLocators.LAST_NAME).send_keys(surname)
        self.driver.find_element(By.XPATH, OrderPageLocators.ADDRESS).send_keys(address)

        # Станция метро
        metro_input = self.driver.find_element(By.XPATH, OrderPageLocators.METRO_STATION)
        metro_input.click()
        metro_input.send_keys(station)

        self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "select-search__option")))
        metro_input.send_keys(Keys.ARROW_DOWN, Keys.ENTER)

        # Телефон
        self.driver.find_element(By.XPATH, OrderPageLocators.PHONE).send_keys(phone)

        # Клик на "Далее"
        self.driver.find_element(By.XPATH, OrderPageLocators.NEXT_BUTTON).click()

    @allure.step("Заполняем вторую форму заказа: дата — {date}, срок аренды — {rent_days}")
    def fill_second_form(self, date, rent_days):
        # Дата
        date_input = self.driver.find_element(By.XPATH, OrderPageLocators.DATE)
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

        # Выпадающий список срока аренды
        self.driver.find_element(By.XPATH, OrderPageLocators.RENT_DROPDOWN).click()
        rent_option = OrderPageLocators.RENT_OPTION_TEMPLATE.format(rent_days)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, rent_option))).click()

        # Цвет самоката
        self.driver.find_element(By.ID, OrderPageLocators.COLOR_BLACK).click()

        # Комментарий
        self.driver.find_element(By.XPATH, OrderPageLocators.COMMENT).send_keys("Тестовый заказ")

        # Кнопка "Заказать" (вторая на странице)
        order_buttons = self.driver.find_elements(By.XPATH, OrderPageLocators.SUBMIT_BUTTON)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", order_buttons[1])
        self.driver.execute_script("arguments[0].click();", order_buttons[1])

        # Кнопка "Да" в модалке
        self.wait.until(EC.element_to_be_clickable((By.XPATH, OrderPageLocators.CONFIRM_BUTTON))).click()

    @allure.step("Проверяем, что заказ был успешно оформлен")
    def is_success_message_displayed(self):
        try:
            success_header = self.wait.until(
                EC.visibility_of_element_located((By.XPATH, OrderPageLocators.SUCCESS_MODAL))
            )
            return "Заказ оформлен" in success_header.text
        except:
            return False
