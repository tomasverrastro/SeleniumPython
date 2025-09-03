import time

import pytest
from selenium.webdriver.common.alert import Alert

from pages.checkout_page import CheckoutPage
from pages.menu_bar import MenuBar
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from tests.base_test import BaseTest
from pages.login_page import LoginPage
from utils.test_data import TestData


class TestPurchase(BaseTest):

    def test_successful_purchase(self):
        """Successful products purchase"""
        menu_bar = MenuBar(self.driver)
        login_page = LoginPage(self.driver)
        products_page = ProductsPage(self.driver)
        checkout_page = CheckoutPage(self.driver)
        cart_page = CartPage(self.driver)

        # Using test data
        test_data = TestData.get_login_data("valid_user")

        login_page.login(test_data["username"], test_data["password"])
        products_page.add_product("Sauce Labs Backpack")
        menu_bar.click_cart()
        cart_page.click_checkout()

        checkout_page.enter_first_name("Jose")
        checkout_page.enter_last_name("Hernandez")
        checkout_page.enter_postal_code("38765")
        checkout_page.click_continue()
        checkout_page.click_finish()

        assert "Thank you for your order!" in checkout_page.get_successful_order_text()





