from selene import browser, be, have
from selene.support.conditions import be


def test_selenium():
    browser.open('https://astondev.ru/')

    # Закрываем cookie-баннер, если он появился (ждём до 3 секунд)
    cookie_button = browser.element(
        "//button[contains(@class, 'cookie') or contains(., 'Подтверждаю')]"
    )
    if cookie_button.wait_until(be.clickable):  # wait_until ждёт до таймаута и возвращает True/False
        cookie_button.click()

    browser.element('[name="name"]').type('Александр')
    browser.element('[name="company"]').type('Aston')
    browser.element('[name="phone"]').type('78879978787')
    browser.element('[name="email"]').type('test@mail.ru')
    browser.element('[name="message"]').type('Test message')

    browser.element('#form_button').click()

    # Ждём появления сообщения и проверяем текст одним действием
    browser.all("//*[contains(normalize-space(), 'отправлена')]").should(
        have.size_greater_than_or_equal(1)
    )