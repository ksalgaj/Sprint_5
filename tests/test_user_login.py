from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import (
    login_button,
    email_input,
    password_input,
    account_button,
    avatar_button,
    profile_text,
)

class TestUserLogin:

    def test_user_login_successful(self, driver: WebDriver, authorized_user):

        user_email = authorized_user['email']
        user_password = authorized_user['password']
        
        driver.get('https://qa-desk.stand.praktikum-services.ru') 

        # Кликнуть по кнопке Вход и регистрация
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(login_button)).click()

        # Заполнить все поля формы авторизации и нажать кнопку «Войти».
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(email_input)).send_keys(user_email)
        driver.find_element(*password_input).send_keys(user_password)
        driver.find_element(*account_button).click()

        # Проверить: произошёл переход на главную страницу, отображается аватар пользователя и имя User.
        avatar = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(avatar_button))
        assert avatar.is_displayed()

        name_element = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(profile_text))
        name = name_element.text
        assert name == 'User.'
