import allure
import pytest

from config import SEARCH_QUERY, NONEXISTENT_QUERY


@allure.epic("Book24 API")
@allure.feature("Поиск")
@allure.title("Успешный поиск книги через API")
@allure.description(
    "Проверка, что API поиска возвращает результаты по существующей книге"
)
@pytest.mark.api
def test_search_book_api(api_client):
    with allure.step("Отправить запрос поиска существующей книги"):
        response, total = api_client.get_total_results(SEARCH_QUERY)

    with allure.step("Проверить статус-код ответа"):
        assert response.status_code == 200

    with allure.step("Проверить, что количество результатов больше нуля"):
        assert total > 0


@allure.epic("Book24 API")
@allure.feature("Поиск")
@allure.title("Поиск несуществующей книги через API")
@allure.description(
    "Проверка, что API поиска не возвращает результаты "
    "по несуществующему запросу"
)
@pytest.mark.api
def test_search_nonexistent_book_api(api_client):
    with allure.step("Отправить запрос поиска несуществующей книги"):
        response, total = api_client.get_total_results(NONEXISTENT_QUERY)

    with allure.step("Проверить статус-код ответа"):
        assert response.status_code == 200

    with allure.step("Проверить, что результаты поиска отсутствуют"):
        assert total == 0


@allure.epic("Book24 API")
@allure.feature("Поиск")
@allure.title("Поиск с пустым запросом через API")
@allure.description(
    "Проверка, что API возвращает ошибку при пустом поисковом запросе"
)
@pytest.mark.api
def test_search_empty_query_api(api_client):
    with allure.step("Отправить запрос с пустой строкой поиска"):
        response = api_client.search_book("")

    with allure.step("Получить JSON ответа"):
        data = response.json()

    with allure.step("Проверить статус-код ответа"):
        assert response.status_code == 400

    with allure.step("Проверить флаг неуспешного ответа"):
        assert data["success"] is False


@allure.epic("Book24 API")
@allure.feature("Поиск")
@allure.title("Проверка структуры ответа API поиска")
@allure.description("Проверка наличия основных полей в ответе API поиска")
@pytest.mark.api
def test_search_response_structure(api_client):
    with allure.step("Отправить запрос поиска"):
        response, data = api_client.get_search_json(SEARCH_QUERY)

    with allure.step("Проверить статус-код ответа"):
        assert response.status_code == 200

    with allure.step("Проверить наличие основных полей ответа"):
        assert "success" in data
        assert "data" in data
        assert "meta" in data
        assert "data" in data["data"]
        assert "included" in data["data"]


@allure.epic("Book24 API")
@allure.feature("Поиск")
@allure.title("Получение id первого товара из результатов поиска")
@allure.description(
    "Проверка, что из API поиска можно получить id первого товара"
)
@pytest.mark.api
def test_get_first_product_id(api_client):
    with allure.step("Получить id первого товара по поисковому запросу"):
        response, product_id = api_client.get_first_product_id(SEARCH_QUERY)

    with allure.step("Проверить статус-код ответа"):
        assert response.status_code == 200

    with allure.step("Проверить, что id товара получен"):
        assert product_id is not None


@allure.epic("Book24 API")
@allure.feature("Корзина")
@allure.title("Добавление товара в корзину через API")
@allure.description("Проверка успешного добавления товара в корзину")
@pytest.mark.api
def test_add_product_to_cart_api(api_client):
    with allure.step("Получить id первого товара из поиска"):
        _, product_id = api_client.get_first_product_id(SEARCH_QUERY)

    with allure.step("Добавить товар в корзину"):
        response = api_client.add_product_to_cart(product_id, quantity=1)

    with allure.step("Проверить статус-код ответа"):
        assert response.status_code == 200

    with allure.step("Получить JSON ответа"):
        data = response.json()

    with allure.step("Проверить успешность добавления товара"):
        assert data["success"] is True
        assert data["data"]["data"]["attributes"]["quantity"] >= 1


@allure.epic("Book24 API")
@allure.feature("Корзина")
@allure.title("Добавление товара в корзину с нулевым количеством")
@allure.description("Проверка, что API возвращает ошибку при quantity = 0")
@pytest.mark.api
def test_add_product_with_zero_quantity(api_client):
    with allure.step("Получить id первого товара из поиска"):
        _, product_id = api_client.get_first_product_id(SEARCH_QUERY)

    with allure.step("Отправить запрос на добавление товара с quantity = 0"):
        response = api_client.add_product_to_cart(product_id, quantity=0)

    with allure.step("Проверить статус-код ответа"):
        assert response.status_code == 400
