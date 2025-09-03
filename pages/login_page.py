from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def __init__(self, driver):
        super().__init__(driver)

    def enter_username(self, username):
        """Ingresa el nombre de usuario"""
        self.send_keys_to_element(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        """Ingresa la contraseña"""
        self.send_keys_to_element(self.PASSWORD_INPUT, password)

    def click_login_button(self):
        """Hace clic en el botón de login"""
        self.click_element(self.LOGIN_BUTTON)

    def login(self, username, password):
        """Proceso completo de login"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def get_error_message(self):
        """Obtiene mensaje de error"""
        if self.is_element_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return None