import allure
import pytest

from config import SEARCH_QUERY, PARTIAL_SEARCH_QUERY, AUTHOR_QUERY
from pages.main_page import MainPage
from pages.product_page import ProductPage


@allure.epic("Book24 UI")
@allure.feature("Поиск")
@allure.title("Поиск книги по полному названию")
@allure.description(
    "Проверка, что после поиска по полному названию "
    "открывается страница результатов"
)
@pytest.mark.ui
def test_search_book_ui(driver):
    main_page = MainPage(driver)

    with allure.step("Выполнить поиск книги"):
        main_page.search_book(SEARCH_QUERY)

    with allure.step("Проверить, что открыт URL страницы поиска"):
        assert (
            "search" in driver.current_url.lower()
            or "q=" in driver.current_url.lower()
        )


@allure.epic("Book24 UI")
@allure.feature("Поиск")
@allure.title("Результаты поиска по полному названию не пустые")
@allure.description(
    "Проверка, что поиск по полному названию возвращает хотя бы один товар"
)
@pytest.mark.ui
def test_search_results_not_empty(driver):
    main_page = MainPage(driver)

    with allure.step("Выполнить поиск книги"):
        main_page.search_book(SEARCH_QUERY)

    with allure.step("Проверить, что поисковая выдача не пустая"):
        assert len(main_page.get_product_links()) > 0


@allure.epic("Book24 UI")
@allure.feature("Карточка товара")
@allure.title("Открытие карточки товара из результатов поиска")
@allure.description("Проверка перехода в карточку первого найденного товара")
@pytest.mark.ui
def test_open_product_card(driver):
    main_page = MainPage(driver)

    with allure.step("Найти книгу"):
        main_page.search_book(SEARCH_QUERY)

    with allure.step("Открыть первую карточку товара"):
        main_page.open_first_product()

    with allure.step("Проверить URL карточки товара"):
        assert "/product/" in driver.current_url


@allure.epic("Book24 UI")
@allure.feature("Карточка товара")
@allure.title("Карточка товара содержит основные элементы")
@allure.description(
    "Проверка наличия названия, цены и кнопки добавления в корзину"
)
@pytest.mark.ui
def test_product_card_contains_main_elements(driver):
    main_page = MainPage(driver)
    product_page = ProductPage(driver)

    with allure.step("Открыть карточку товара из поиска"):
        main_page.search_book(SEARCH_QUERY)
        main_page.open_first_product()

    with allure.step("Проверить отображение названия товара"):
        assert product_page.get_title().is_displayed()

    with allure.step("Проверить отображение цены товара"):
        assert product_page.get_price().is_displayed()

    with allure.step("Проверить отображение кнопки добавления в корзину"):
        assert product_page.get_add_to_cart_button().is_displayed()


@allure.epic("Book24 UI")
@allure.feature("Корзина")
@allure.title("Добавление товара в корзину из карточки товара")
@allure.description(
    "Проверка, что после добавления товара увеличивается счётчик корзины"
)
@pytest.mark.ui
def test_add_product_to_cart(driver):
    main_page = MainPage(driver)
    product_page = ProductPage(driver)

    with allure.step("Открыть карточку товара из поиска"):
        main_page.search_book(SEARCH_QUERY)
        main_page.open_first_product()

    with allure.step("Добавить товар в корзину"):
        product_page.add_to_cart()

    with allure.step("Проверить, что счётчик корзины увеличился"):
        assert int(product_page.get_cart_counter().text) >= 1


@allure.epic("Book24 UI")
@allure.feature("Поиск")
@allure.title("Поиск книги по частичному названию")
@allure.description(
    "Проверка, что поиск по части названия возвращает результаты"
)
@pytest.mark.ui
def test_search_by_partial_book_title(driver):
    main_page = MainPage(driver)

    with allure.step("Выполнить поиск по частичному названию"):
        main_page.search_book(PARTIAL_SEARCH_QUERY)

    with allure.step("Проверить, что результаты поиска найдены"):
        assert len(main_page.get_product_links()) > 0


@allure.epic("Book24 UI")
@allure.feature("Поиск")
@allure.title("Поиск книги по имени автора")
@allure.description("Проверка, что поиск по автору возвращает результаты")
@pytest.mark.ui
def test_search_by_author_name(driver):
    main_page = MainPage(driver)

    with allure.step("Выполнить поиск по имени автора"):
        main_page.search_book(AUTHOR_QUERY)

    with allure.step("Проверить, что результаты поиска найдены"):
        assert len(main_page.get_product_links()) > 0
