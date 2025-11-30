# locators/main_page_locators.py

from selenium.webdriver.common.by import By


class MainPageLocators:
    ACCEPT_COOKIES_BUTTON = "rcc-confirm-button"

    # FAQ
    FAQ_QUESTION_CLASS = "accordion__button"
    FAQ_ANSWERS = (By.CLASS_NAME, "accordion__panel")

    # Кнопки заказа
    TOP_ORDER_BUTTON_CLASS = "Button_Button__ra12g"
    BOTTOM_ORDER_BUTTONS = "//button[text()='Заказать']"

    # Логотипы
    LOGO_SCOOTER = "Header_LogoScooter__3lsAR"
    LOGO_YANDEX = "Header_LogoYandex__3TSOI"
