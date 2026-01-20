import random

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators import (
    create_listing_button, login_required_modal_title, listing_title_input,
    listing_description_input, listing_price_input, category_dropdown,
    city_dropdown, avatar_button, category_option_books, city_option_ekb,
    used_radiobutton, publish_button, cards, latest_listing_card, next_button,
    input_search, login_button, email_input, password_input, account_button
)

class TestCreateListing:

    @staticmethod
    def get_last_listing_title(driver: WebDriver):

        while True:
            latest_listing_card_el = driver.find_element(*latest_listing_card)
            try:
                next_button_el = driver.find_element(*next_button)
                if not next_button_el.is_enabled():
                    break
                next_button_el.click()
                WebDriverWait(driver, 5).until(expected_conditions.staleness_of(latest_listing_card_el))
            except:
                break

        return driver.find_element(*latest_listing_card).text

    def test_create_listing_unauthorized_user(self, driver: WebDriver):

        driver.get('https://qa-desk.stand.praktikum-services.ru') 

        # Нажать кнопку «Разместить объявление».
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(create_listing_button)).click()

        # Проверить: отображается модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь».
        modal_title = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(login_required_modal_title))

        assert modal_title.text == 'Чтобы разместить объявление, авторизуйтесь'


    def test_create_listing_authorized_user(self, driver: WebDriver, authorized_user):

        user_email = authorized_user['email']
        user_password = authorized_user['password']

        driver.get('https://qa-desk.stand.praktikum-services.ru') 

        # Авторизоваться под заранее созданным пользователем.
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(login_button)).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(email_input)).send_keys(user_email)
        driver.find_element(*password_input).send_keys(user_password)
        driver.find_element(*account_button).click()

        # перейти в мои объявления и запомнить титл последней карточки на сайте
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(avatar_button)).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(cards))

        title_before = self.get_last_listing_title(driver)

        # Нажать "Разместить объявление"
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(create_listing_button)).click()

        # Заполнить все поля формы: «Название», «Описание товара», «Стоимость» — стоимость должна быть указана в числовом формате.
        listing_name = f"Название товара: {random.randint(100, 999)}"
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(listing_title_input)).send_keys(listing_name)
       
        driver.find_element(*listing_description_input).send_keys('Тестовое описание товара')
        driver.find_element(*listing_price_input).send_keys('1000')

        # Выбрать из Dropdown «Категорию» и «Город».
        driver.find_element(*category_dropdown).click()
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(category_option_books)).click()

        driver.find_element(*city_dropdown).click()
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(city_option_ekb)).click()

        # Выбрать RabioButton «Состояние товара».
        driver.find_element(*used_radiobutton).click()

        # Нажать кнопку «Опубликовать».
        driver.find_element(*publish_button).click()

        # Дождаться открытия главной страницы
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(input_search))

        # Перейти в профиль пользователя.
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(avatar_button)).click()

        # Проверить: в блоке «Мои объявления» отображается созданное объявление.
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(cards))

        title_after = self.get_last_listing_title(driver)

        assert title_before != title_after
        assert title_after == listing_name
        