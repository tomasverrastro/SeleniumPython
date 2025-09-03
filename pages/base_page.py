from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
from config.config import Config


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def find_element(self, locator):
        """Encuentra un elemento con espera explícita"""
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise Exception(f"Elemento no encontrado: {locator}")

    def find_elements(self, locator):
        """Encuentra múltiples elementos"""
        return self.driver.find_elements(*locator)

    def click_element(self, locator):
        """Click en elemento con espera a que sea clickeable"""
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except TimeoutException:
            raise Exception(f"Elemento no clickeable: {locator}")

    def send_keys_to_element(self, locator, text):
        """Envía texto a un elemento"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Obtiene el texto de un elemento"""
        return self.find_element(locator).text

    def is_element_visible(self, locator, timeout=5):
        """Verifica si un elemento es visible"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_element_to_disappear(self, locator, timeout=10):
        """Espera a que un elemento desaparezca"""
        try:
            WebDriverWait(self.driver, timeout).until_not(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def scroll_to_element(self, locator):
        """Hace scroll hasta un elemento"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def hover_over_element(self, locator):
        """Hace hover sobre un elemento"""
        element = self.find_element(locator)
        ActionChains(self.driver).move_to_element(element).perform()

    def get_current_url(self):
        """Obtiene la URL actual"""
        return self.driver.current_url

    def get_page_title(self):
        """Obtiene el título de la página"""
        return self.driver.title