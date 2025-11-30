# locators/order_page_locators.py

class OrderPageLocators:
    FIRST_NAME = "//input[@placeholder='* Имя']"
    LAST_NAME = "//input[@placeholder='* Фамилия']"
    ADDRESS = "//input[@placeholder='* Адрес: куда привезти заказ']"
    METRO_STATION = "//input[@placeholder='* Станция метро']"
    PHONE = "//input[@placeholder='* Телефон: на него позвонит курьер']"
    NEXT_BUTTON = "//button[text()='Далее']"

    DATE = "//input[@placeholder='* Когда привезти самокат']"
    RENT_DROPDOWN = "//div[@class='Dropdown-control']"
    RENT_OPTION_TEMPLATE = "//div[@class='Dropdown-option' and contains(text(), '{}')]"

    COLOR_BLACK = "black"
    COMMENT = "//input[@placeholder='Комментарий для курьера']"
    SUBMIT_BUTTON = "//button[text()='Заказать']"
    CONFIRM_BUTTON = "//div[contains(@class,'Order_Buttons')]/button[text()='Да']"
    SUCCESS_MODAL = "//div[contains(@class, 'Order_ModalHeader')]"
