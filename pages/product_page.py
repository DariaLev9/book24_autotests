import allure

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ProductPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "h1.product-detail-page__title")
    PRICE = (By.CSS_SELECTOR, "span.product-sidebar-price__price")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button.product-card__add-to-cart")
    CART_COUNTER = (By.CSS_SELECTOR, "span.header-cart__counter")

    @allure.step("Получить заголовок карточки товара")
    def get_title(self) -> WebElement:
        return self.wait.until(
            EC.visibility_of_element_located(self.TITLE)
        )

    @allure.step("Получить цену товара")
    def get_price(self) -> WebElement:
        return self.wait.until(
            EC.visibility_of_element_located(self.PRICE)
        )

    @allure.step("Получить кнопку добавления товара в корзину")
    def get_add_to_cart_button(self) -> WebElement:
        return self.wait.until(
            EC.presence_of_element_located(self.ADD_TO_CART_BUTTON)
        )

    @allure.step("Добавить товар в корзину")
    def add_to_cart(self) -> None:
        button = self.get_add_to_cart_button()
        self.scroll_to_element(button)
        self.wait.until(
            EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON)
        )
        self.click_by_js(button)

    @allure.step("Получить счётчик товаров в корзине")
    def get_cart_counter(self) -> WebElement:
        return self.wait.until(
            EC.visibility_of_element_located(self.CART_COUNTER)
        )
