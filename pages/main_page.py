from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class MainPage(BasePage):
    # Локаторы собраны в одном месте — при изменении сайта правим только тут
    URL = 'https://astondev.ru/'
    SUCCESS_MESSAGE_XPATH = "//*[contains(normalize-space(), 'Заявка отправлена')]"

    def open_main_page(self):
        self.open(self.URL)
        self.close_cookie_banner()
        return self

    def fill_form(self, *, name: str, company: str, phone: str, email: str, message: str):
        self.fill_field('name', name)
        self.fill_field('company', company)
        self.fill_field('phone', phone)
        self.fill_field('email', email)
        self.fill_field('message', message)
        return self

    def submit_form(self):
        self.click('#form_button')
        return self

    def get_success_message(self) -> str:
        element = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.SUCCESS_MESSAGE_XPATH))
        )
        return element.text

    def wait_for_success_message(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, self.SUCCESS_MESSAGE_XPATH))
        )