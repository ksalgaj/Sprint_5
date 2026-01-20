import time

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators import (
    login_button, no_account_button, email_input, 
    password_input, submit_password_input, create_account_button, 
    avatar_button, profile_text, email_error, password_error, 
    submit_password_error, email_error_message
)

class TestUserRegistration:

    def test_user_registration_successful(self, driver: WebDriver):

        driver.get('https://qa-desk.stand.praktikum-services.ru') 

        # Нажать кнопку «Вход и регистрация».
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(login_button)).click()

        # Нажать кнопку «Нет аккаунта». Ввести данные 
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(no_account_button)).click()

        # Заполнить все поля формы регистрации и нажать кнопку «Создать аккаунт».
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(email_input))
        email = f"user_{int(time.time())}@mail.ru"
        driver.find_element(*email_input).send_keys(email)
        driver.find_element(*password_input).send_keys('1234')
        driver.find_element(*submit_password_input).send_keys('1234')
        driver.find_element(*create_account_button).click()

        # Проверить: произошёл переход на главную страницу, отображается аватар пользователя и имя User.
        avatar = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(avatar_button))
        assert avatar.is_displayed()

        name_element = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(profile_text))
        name = name_element.text
        assert name == 'User.'

    def test_user_registration_invalid_email(self, driver: WebDriver):

        driver.get('https://qa-desk.stand.praktikum-services.ru') 

        # Нажать кнопку «Вход и регистрация».
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(login_button)).click()

        # Нажать кнопку «Нет аккаунта». 
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(no_account_button)).click()

        # Заполнить поле Email формы регистрации и нажать кнопку «Создать аккаунт».
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(email_input))
        driver.find_element(*email_input).send_keys("invalid-email")
        driver.find_element(*create_account_button).click()

        # Проверить: поля Email, «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка».
        error_message_element = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(email_error_message)
        )

        assert error_message_element.text == 'Ошибка'

        classes_email = driver.find_element(*email_error).get_attribute('class')
        assert 'Error' in classes_email

        classes_password = driver.find_element(*password_error).get_attribute('class')
        assert 'Error' in classes_password

        classes_submit_password = driver.find_element(*submit_password_error).get_attribute('class')
        assert 'Error' in classes_submit_password

    def test_registration_existing_user(self, driver: WebDriver, authorized_user):

        user_email = authorized_user['email']
        user_password = authorized_user['password']

        driver.get('https://qa-desk.stand.praktikum-services.ru') 

        # Нажать кнопку «Вход и регистрация».
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(login_button)).click()

        # Нажать кнопку «Нет аккаунта». Ввести данные 
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(no_account_button)).click()

        driver.find_element(*email_input).send_keys(user_email)
        driver.find_element(*password_input).send_keys(user_password)
        driver.find_element(*submit_password_input).send_keys(user_password)
        driver.find_element(*create_account_button).click()

        # Проверить: поля Email, «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка».
        error_message_element = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(email_error_message)
        )
        assert error_message_element.text == 'Ошибка'

        classes_email = driver.find_element(*email_error).get_attribute('class')
        assert 'Error' in classes_email

        classes_password = driver.find_element(*password_error).get_attribute('class')
        assert 'Error' in classes_password

        classes_submit_password = driver.find_element(*submit_password_error).get_attribute('class')
        assert 'Error' in classes_submit_password
