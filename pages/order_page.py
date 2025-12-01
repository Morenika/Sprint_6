from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.by import By


class OrderPage(BasePage):
    @allure.step("Заполняем первую форму заказа: {name} {surname}, {address}, станция: {station}, телефон: {phone}")
    def fill_first_form(self, name, surname, address, station, phone):
        self.fill(OrderPageLocators.FIRST_NAME, name)
        self.fill(OrderPageLocators.LAST_NAME, surname)
        self.fill(OrderPageLocators.ADDRESS, address)

        # Ввод станции метро
        metro_input = self.find(OrderPageLocators.METRO_STATION)
        metro_input.click()
        metro_input.send_keys(station)
        self.wait.until(EC.visibility_of_element_located((OrderPageLocators.METRO_OPTION)))
        metro_input.send_keys(Keys.ARROW_DOWN, Keys.ENTER)

        self.fill(OrderPageLocators.PHONE, phone)
        self.click(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполняем вторую форму заказа: дата — {date}, срок аренды — {rent_days}")
    def fill_second_form(self, date, rent_days):
        date_input = self.find(OrderPageLocators.DATE)
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

        self.click(OrderPageLocators.RENT_DROPDOWN)
        rent_option = OrderPageLocators.RENT_OPTION_TEMPLATE.format(rent_days)
        self.click((By.XPATH, rent_option))

        self.click(OrderPageLocators.COLOR_BLACK)
        self.fill(OrderPageLocators.COMMENT, "Тестовый заказ")

        buttons = self.driver.find_elements(*OrderPageLocators.SUBMIT_BUTTON)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", buttons[1])
        self.driver.execute_script("arguments[0].click();", buttons[1])

        self.click(OrderPageLocators.CONFIRM_BUTTON)

    @allure.step("Проверяем, что заказ был успешно оформлен")
    def is_success_message_displayed(self):
        try:
            success_header = self.wait.until(
                EC.visibility_of_element_located(OrderPageLocators.SUCCESS_MODAL)
            )
            return "Заказ оформлен" in success_header.text
        except:
            return False
