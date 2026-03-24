import allure
from typing import List

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC

from config import BASE_URL
from pages.base_page import BasePage


class MainPage(BasePage):
    SEARCH_INPUT = (By.NAME, "q")
    PRODUCT_LINKS = (By.CSS_SELECTOR, "a[href*='/product/']")

    @allure.step("Открыть главную страницу Book24")
    def open_main_page(self) -> None:
        self.open(BASE_URL)

    @allure.step("Выполнить поиск по запросу: {query}")
    def search_book(self, query: str) -> None:
        self.open_main_page()

        search_input = self.wait.until(
            EC.visibility_of_element_located(self.SEARCH_INPUT)
        )
        search_input.clear()
        search_input.send_keys(query)
        search_input.send_keys(Keys.ENTER)

        self.wait.until(EC.url_contains("search"))

    @allure.step("Получить список товаров из поисковой выдачи")
    def get_product_links(self) -> List[WebElement]:
        self.wait.until(
            EC.presence_of_element_located(self.PRODUCT_LINKS)
        )
        return self.driver.find_elements(*self.PRODUCT_LINKS)

    @allure.step("Открыть первую карточку товара из поисковой выдачи")
    def open_first_product(self) -> None:
        first_product = self.wait.until(
            EC.element_to_be_clickable(self.PRODUCT_LINKS)
        )
        first_product.click()
        self.wait.until(EC.url_contains("/product/"))

    @allure.step("Получить названия товаров из поисковой выдачи")
    def get_search_result_titles(self) -> List[str]:
        items = self.get_product_links()
        return [item.text.strip() for item in items if item.text.strip()]
