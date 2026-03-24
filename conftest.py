import pytest
from selenium import webdriver

from api.book24_api import Book24Api
from config import BASE_URL, HEADERS, COOKIES, BASKET_ID


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def api_client():
    return Book24Api(
        base_url=BASE_URL,
        headers=HEADERS,
        cookies=COOKIES,
        basket_id=BASKET_ID,
    )
