from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common import TimeoutException


class BasePage:
    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        self.driver.get(url)

    def close_cookie_banner(self):
        """Закрывает баннер cookies, если он есть."""
        try:
            cookie_button = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable((
                    By.XPATH,
                    "//button[contains(@class, 'cookie') or contains(., 'Подтверждаю')]"
                ))
            )
            cookie_button.click()
        except TimeoutException:
            pass  # баннера нет — просто продолжаем

    def fill_field(self, name: str, value: str):
        field = self.wait.until(
            EC.visibility_of_element_located((By.NAME, name))
        )
        field.send_keys(value)

    def click(self, selector: str):
        element = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        element.click()