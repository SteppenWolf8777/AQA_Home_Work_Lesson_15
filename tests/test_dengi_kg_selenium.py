import pytest
from pages.main_page import MainPage


@pytest.fixture(scope='function', autouse=True)
def driver():
    from selenium import webdriver
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_selenium(driver):
    page = MainPage(driver)
    page.open_main_page()
    page.fill_form(
        name='Александр',
        company='Aston',
        phone='78879978787',
        email='test@mail.ru',
        message='Test message',
    )
    page.submit_form()
    page.wait_for_success_message()

    assert 'Заявка отправлена!' in page.get_success_message()