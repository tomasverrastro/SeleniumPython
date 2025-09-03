import pytest
from utils.driver_manager import DriverManager
from config.config import Config


class BaseTest:
    driver = None

    @pytest.fixture(autouse=True)
    def setup_and_teardown(self):
        """Setup y teardown que se ejecuta antes y después de cada test"""
        # Setup
        self.driver_manager = DriverManager()
        self.driver = self.driver_manager.get_driver()
        self.driver.get(Config.BASE_URL)

        yield  # Aquí se ejecuta el test

        # Teardown
        self.driver_manager.quit_driver()

    @pytest.fixture(scope="class")
    def class_setup_teardown(self):
        """Setup y teardown a nivel de clase"""
        print("Setup a nivel de clase")
        yield
        print("Teardown a nivel de clase")

    def take_screenshot(self, name):
        """Toma screenshot"""
        screenshot_path = f"reports/screenshots/{name}.png"
        self.driver.save_screenshot(screenshot_path)
        return screenshot_path