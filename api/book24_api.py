import allure
import requests

from typing import Any, Dict, Optional, Tuple

from config import API_TIMEOUT


class Book24Api:
    def __init__(
        self,
        base_url: str,
        headers: Optional[Dict[str, str]] = None,
        cookies: Optional[Dict[str, str]] = None,
        basket_id: Optional[str] = None,
    ) -> None:
        self.base_url = base_url
        self.headers = headers or {}
        self.cookies = cookies or {}
        self.basket_id = basket_id

        self.session = requests.Session()
        self.session.headers.update(self.headers)
        self.session.cookies.update(self.cookies)

    @allure.step("Отправить API-запрос на поиск книги: {query}")
    def search_book(
        self, query: str, per_page: int = 30, page: int = 1
    ) -> requests.Response:
        params = {
            "match": query,
            "per-page": per_page,
            "page": page,
            "filterPreset": "search-page",
            "sortPreset": "-popular",
        }

        return self.session.get(
            f"{self.base_url}/api/v1/internal/search/",
            params=params,
            timeout=API_TIMEOUT,
        )

    @allure.step("Получить JSON ответа поиска для запроса: {query}")
    def get_search_json(
        self, query: str
    ) -> Tuple[requests.Response, Dict[str, Any]]:
        response = self.search_book(query)
        return response, response.json()

    @allure.step("Получить количество результатов поиска для запроса: {query}")
    def get_total_results(
        self, query: str
    ) -> Tuple[requests.Response, int]:
        response, data = self.get_search_json(query)
        total = data["data"]["data"]["attributes"]["pagination"]["total"]
        return response, total

    @allure.step(
        "Получить id первого товара из поисковой выдачи по запросу: {query}"
    )
    def get_first_product_id(
        self, query: str
    ) -> Tuple[requests.Response, Optional[str]]:
        response, data = self.get_search_json(query)
        included = data["data"]["included"]

        for item in included:
            if item.get("type") == "product":
                return response, item.get("id")

        return response, None

    @allure.step(
        "Добавить товар с id={product_id} в корзину в количестве {quantity}"
    )
    def add_product_to_cart(
        self, product_id: str, quantity: int = 1
    ) -> requests.Response:
        payload = {
            "basketId": self.basket_id,
            "productId": product_id,
            "quantity": quantity,
            "asPreOrder": False,
            "asGift": False,
            "parameters": {
                "index": 1,
                "itemListName": "search_results",
            },
        }

        return self.session.post(
            f"{self.base_url}/api/v1/baskets/{self.basket_id}/item/",
            json=payload,
            timeout=API_TIMEOUT,
        )
