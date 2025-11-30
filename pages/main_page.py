import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from locators.main_page_locators import MainPageLocators


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открываем главную страницу")
    def open(self):
        self.driver.get("https://qa-scooter.praktikum-services.ru/")

    @allure.step("Принимаем куки")
    def accept_cookies(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, MainPageLocators.ACCEPT_COOKIES_BUTTON))).click()

    @allure.step("Кликаем по FAQ вопросу №{index}")
    def click_faq_question_by_index(self, index):
        questions = self.driver.find_elements(By.CLASS_NAME, MainPageLocators.FAQ_QUESTION_CLASS)
        question = questions[index]
        self.driver.execute_script("arguments[0].scrollIntoView(true);", question)
        self.wait.until(EC.element_to_be_clickable(question)).click()

    @allure.step("Получаем текст ответа на вопрос №{index}")
    def get_faq_answer_text_by_index(self, index):
        answers = self.driver.find_elements(*MainPageLocators.FAQ_ANSWERS)
        self.wait.until(EC.visibility_of(answers[index]))
        return answers[index].text

    @allure.step("Кликаем по кнопке 'Заказать' сверху")
    def click_top_order_button(self):
        self.driver.find_element(By.CLASS_NAME, MainPageLocators.TOP_ORDER_BUTTON_CLASS).click()

    @allure.step("Кликаем по кнопке 'Заказать' снизу")
    def scroll_to_bottom_order_button_and_click(self):
        buttons = self.driver.find_elements(By.XPATH, MainPageLocators.BOTTOM_ORDER_BUTTONS)
        self.driver.execute_script("arguments[0].scrollIntoView();", buttons[1])
        self.wait.until(EC.element_to_be_clickable(buttons[1])).click()

    @allure.step("Кликаем на логотип 'Самокат'")
    def click_logo_scooter(self):
        self.driver.find_element(By.CLASS_NAME, MainPageLocators.LOGO_SCOOTER).click()

    @allure.step("Кликаем на логотип Яндекса")
    def click_logo_yandex(self):
        self.driver.find_element(By.CLASS_NAME, MainPageLocators.LOGO_YANDEX).click()
