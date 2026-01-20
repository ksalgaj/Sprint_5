import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver 
    driver.quit()

@pytest.fixture
def authorized_user():
    return {
        'email': 'test_1234@mail.com',
        'password': '1234'
    }