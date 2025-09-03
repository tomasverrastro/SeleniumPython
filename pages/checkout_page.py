from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    SUCCESSFUL_ORDER_TEXT = (By.CLASS_NAME, "complete-header")


    def __init__(self, driver):
        super().__init__(driver)

    def enter_first_name(self, name):
        self.send_keys_to_element(self.FIRST_NAME_INPUT, name)

    def enter_last_name(self, name):
        self.send_keys_to_element(self.LAST_NAME_INPUT, name)

    def enter_postal_code(self, code):
        self.send_keys_to_element(self.POSTAL_CODE_INPUT, code)

    def click_continue(self):
        self.click_element(self.CONTINUE_BUTTON)

    def click_finish(self):
        self.click_element(self.FINISH_BUTTON)

    def get_successful_order_text(self):
        return self.get_text(self.SUCCESSFUL_ORDER_TEXT)



