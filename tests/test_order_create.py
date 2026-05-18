import allure

from data import ErrorMessages, OrderData
from helpers import create_order, get_ingredients


@allure.feature("Создание заказа")
class TestOrderCreate:
    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_authorized_with_ingredients(self, registered_user):
        ingredients = get_ingredients()
        ids = [ingredients["bun"], ingredients["sauce"]]
        response = create_order(ids, registered_user["access_token"])
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "order" in data and "number" in data["order"]

    @allure.title("Создание заказа без авторизации с валидными ингредиентами")
    def test_create_order_anonymous_with_ingredients(self):
        ingredients = get_ingredients()
        ids = [ingredients["bun"], ingredients["main"]]
        response = create_order(ids)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "order" in data and "number" in data["order"]

    @allure.title("Создание заказа с авторизацией, но без ингредиентов")
    def test_create_order_authorized_without_ingredients(self, registered_user):
        response = create_order([], registered_user["access_token"])
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.INGREDIENT_IDS_REQUIRED

    @allure.title("Создание заказа с авторизацией и неверным хешем ингредиента")
    def test_create_order_invalid_ingredient_hash(self, registered_user):
        response = create_order(
            [OrderData.get_invalid_ingredient_id()],
            registered_user["access_token"],
        )
        assert response.status_code == 500
