# locators/main_page_locators.py
from selenium.webdriver.common.by import By

class MainPageLocators:
    # Кнопка "Принять куки"
    ACCEPT_COOKIES_BUTTON = (By.ID, "rcc-confirm-button")

    # FAQ
    FAQ_QUESTIONS = (By.CLASS_NAME, "accordion__button")
    FAQ_ANSWERS = (By.CLASS_NAME, "accordion__panel")

    # Кнопки "Заказать"
    TOP_ORDER_BUTTON = (By.CLASS_NAME, "Button_Button__ra12g")
    BOTTOM_ORDER_BUTTONS = (By.XPATH, "//button[text()='Заказать']")

    # Логотипы
    LOGO_SCOOTER = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    LOGO_YANDEX = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")
