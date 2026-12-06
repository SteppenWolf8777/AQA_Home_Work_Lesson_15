import pytest
from selene import browser


@pytest.fixture(scope="function", autouse=True)
def browser_setup():
    browser.config.timeout = 15
    browser.config.driver_name = "chrome"
    browser.config.base_url = "https://github.com"
    browser.config.window_width = 1920
    browser.config.window_height = 1080
