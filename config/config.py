import os
from enum import Enum


class BrowserType(Enum):
    CHROME = "chrome"
    FIREFOX = "firefox"
    EDGE = "edge"


class Config:
    # URLs
    BASE_URL = os.getenv('BASE_URL', 'https://www.saucedemo.com')

    # Browser settings
    BROWSER = os.getenv('BROWSER', BrowserType.CHROME.value)
    HEADLESS = os.getenv('HEADLESS', 'False').lower() == 'true'

    # Timeouts
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20

    # Test data
    TEST_DATA_PATH = 'utils/test_data.json'