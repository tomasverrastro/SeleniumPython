import pytest
from tests.base_test import BaseTest
from pages.login_page import LoginPage
from utils.test_data import TestData


class TestLogin(BaseTest):

    def test_successful_login(self):
        """Successful login test"""
        login_page = LoginPage(self.driver)

        # Using test data
        test_data = TestData.get_login_data("valid_user")

        login_page.login(test_data["username"], test_data["password"])

        # Assertions
        assert "https://www.saucedemo.com/inventory.html" in self.driver.current_url.lower()
        assert login_page.get_page_title() == "Swag Labs"

    @pytest.mark.parametrize("username,password", [
        ("standard_user", "password123"),
        ("wrong_user", "secret_sauce")
    ])
    def test_invalid_login(self, username, password):
        """Login test with invalid credentials"""
        login_page = LoginPage(self.driver)
        login_page.login(username, password)

        # Assertions
        error_message = login_page.get_error_message()
        assert error_message is not None
        assert "username and password do not match" in error_message.lower()

    @pytest.mark.parametrize("username,password,expected_text", [
        ("", "secret_sauce", "username is required"),
        ("standard_user", "", "password is required"),
    ])
    def test_empty_credentials(self, username, password, expected_text):
        """Login test with empty username and password"""
        login_page = LoginPage(self.driver)
        login_page.login(username, password)

        # Assertions
        error_message = login_page.get_error_message()
        assert error_message is not None
        assert expected_text in error_message.lower()