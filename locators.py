from selenium.webdriver.common.by import By

login_button = (By.XPATH, "//button[text()='Вход и регистрация']")
no_account_button = (By.XPATH, "//button[text()='Нет аккаунта']")
email_input = (By.NAME, "email")
password_input = (By.NAME, "password")
submit_password_input = (By.NAME, "submitPassword")
create_account_button = (By.XPATH, "//button[text()='Создать аккаунт']")

avatar_button = (By.CSS_SELECTOR, ".circleSmall")
profile_text = (By.CSS_SELECTOR, ".profileText.name")

email_error = (By.XPATH, "//input[@name='email']/..")
password_error = (By.XPATH, "//input[@name='password']/..")
submit_password_error = (By.XPATH, "//input[@name='submitPassword']/..")
email_error_message = (By.XPATH, "//span[@class='input_span__yWPqB' and text()='Ошибка']")

account_button = (By.XPATH, "//button[text()='Войти']")
logout_button = (By.XPATH, "//button[text()='Выйти']")

create_listing_button = (By.XPATH, "//button[text()='Разместить объявление']")
login_required_modal_title = (By.XPATH, "//h1[text()='Чтобы разместить объявление, авторизуйтесь']")

listing_title_input = (By.NAME, "name")
listing_description_input = (By.XPATH, "//textarea[@name='description']")
listing_price_input = (By.NAME, "price") 

category_dropdown = (By.XPATH, "//input[@name='category']/following-sibling::button")
category_option_books = (By.XPATH, "//span[text()='Книги']")

city_dropdown = (By.XPATH, "//input[@name='city']/following-sibling::button")
city_option_ekb = (By.XPATH, "//span[text()='Екатеринбург']")

used_radiobutton = (By.XPATH, "//label[@class='h2' and text()='Б/У']")

publish_button = (By.XPATH, "//button[text()='Опубликовать']")

cards = (By.CSS_SELECTOR, "div.profilePage_listningBlock__Fi6E5 div.grid_threeColumns__ldn5D > div.card")

latest_listing_card = (By.XPATH, "(//div[@class='grid_threeColumns__ldn5D']//div[@class='card']//div[@class='about']//h2[@class='h2'])[last()]")

next_button = (By.CSS_SELECTOR, "div.profilePage_listningBlock__Fi6E5 button.arrowButton--right")

input_search = (By.CSS_SELECTOR, ".input_inputDefaultSearch__EKhe3")