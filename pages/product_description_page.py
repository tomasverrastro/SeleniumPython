from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductDescriptionPage(BasePage):
    DESCRIPTION_TEXT = (By.CLASS_NAME, "inventory_details_desc large_size")

    def __init__(self, driver):
        super().__init__(driver)

    def get_product_description(self):
        if self.is_element_visible(self.DESCRIPTION_TEXT):
            return self.get_text(self.DESCRIPTION_TEXT)
        return None


