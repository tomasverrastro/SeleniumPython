from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MenuBar(BasePage):

    MENU_BAR_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_BUTTON = (By.ID, "logout_sidebar_link")
    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        super().__init__(driver)

    def click_menu_bar(self):
        self.click_element(MenuBar.MENU_BAR_BUTTON)

    def click_logout(self):
        self.click_element(MenuBar.LOGOUT_BUTTON)

    def click_cart(self):
        self.click_element(MenuBar.CART_BUTTON)
