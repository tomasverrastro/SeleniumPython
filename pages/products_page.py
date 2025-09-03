from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductsPage(BasePage):
    SORT_SELECTOR = (By.CLASS_NAME, "product_sort_container")

    def __init__(self, driver):
        super().__init__(driver)


    def add_product(self, product_name):
        self.find_element((By.XPATH, f"//div[@class='inventory_item_description' and contains(., '{product_name}')]//button")).click()
    def select_sort_order(self, order):
        self.click_element(self.SORT_SELECTOR)
        self.click_element((By.XPATH, f"//option[normalize-space(text())='{order}']"))

    def click_product(self, product_name):
        self.click_element((By.CSS_SELECTOR, f"//a[normalize-space(text())='{product_name}']"))
