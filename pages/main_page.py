# main_page.py
import allure
from selenium.webdriver.common.by import By
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class MainPage(BasePage):

    @allure.step("Открываем главную страницу")
    def open(self):
        super().open("https://qa-scooter.praktikum-services.ru/")

    @allure.step("Принимаем куки")
    def accept_cookies(self):
        self.click(MainPageLocators.ACCEPT_COOKIES_BUTTON)

    @allure.step("Кликаем по FAQ вопросу №{index}")
    def click_faq_question_by_index(self, index):
        questions = self.driver.find_elements(*MainPageLocators.FAQ_QUESTIONS)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", questions[index])
        self.wait.until(EC.element_to_be_clickable(questions[index])).click()

    @allure.step("Получаем текст ответа на вопрос №{index}")
    def get_faq_answer_text_by_index(self, index):
        answers = self.driver.find_elements(*MainPageLocators.FAQ_ANSWERS)
        self.wait.until(EC.visibility_of(answers[index]))
        return answers[index].text

    @allure.step("Кликаем по кнопке 'Заказать' сверху")
    def click_top_order_button(self):
        self.click(MainPageLocators.TOP_ORDER_BUTTON)

    @allure.step("Кликаем по кнопке 'Заказать' снизу")
    def scroll_to_bottom_order_button_and_click(self):
        buttons = self.driver.find_elements(*MainPageLocators.BOTTOM_ORDER_BUTTONS)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", buttons[1])
        self.wait.until(EC.element_to_be_clickable(buttons[1])).click()

    @allure.step("Кликаем на логотип 'Самокат'")
    def click_logo_scooter(self):
        self.click(MainPageLocators.LOGO_SCOOTER)

    @allure.step("Кликаем на логотип Яндекса")
    def click_logo_yandex(self):
        self.click(MainPageLocators.LOGO_YANDEX)

    @allure.step("Переход на новую вкладку")
    def switch_to_yandex_tab(self):
        self.wait_for_new_tab_and_switch()
        self.wait_until_url_has_http()


