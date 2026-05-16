import allure
import requests

from data import BASE_URL, Endpoints, ErrorMessages, OrderData, UserData


@allure.feature("Создание заказа")
class TestOrderCreate:
    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_authorized_with_ingredients(self, registered_user, ingredients):
        # Тест проверяет успешное создание заказа авторизованным пользователем
        # Берём ID булки и соуса, отправляем POST-запрос, проверяем ответ
        ids = [ingredients["bun"], ingredients["sauce"]]
        response = requests.post(
            f"{BASE_URL}{Endpoints.ORDERS}",
            json={"ingredients": ids},
            headers=UserData.get_auth_header(registered_user["access_token"]),
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "order" in data and "number" in data["order"]
        assert isinstance(data["order"]["number"], int)

    @allure.title("Создание заказа без авторизации с валидными ингредиентами")
    def test_create_order_anonymous_with_ingredients(self, ingredients):
        # Тест проверяет, что неавторизованный пользователь может создать заказ
        ids = [ingredients["bun"], ingredients["main"]]
        response = requests.post(
            f"{BASE_URL}{Endpoints.ORDERS}",
            json={"ingredients": ids},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "order" in data and "number" in data["order"]
        assert isinstance(data["order"]["number"], int)

    @allure.title("Создание заказа с авторизацией, но без ингредиентов")
    def test_create_order_authorized_without_ingredients(self, registered_user):
        # Тест проверяет, что API возвращает ошибку при создании заказа без ингредиентов
        response = requests.post(
            f"{BASE_URL}{Endpoints.ORDERS}",
            json={"ingredients": []},
            headers=UserData.get_auth_header(registered_user["access_token"]),
        )
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.INGREDIENT_IDS_REQUIRED

    @allure.title("Создание заказа с авторизацией и неверным хешем ингредиента")
    def test_create_order_invalid_ingredient_hash(self, registered_user):
        # Тест проверяет, что при передаче невалидного хеша возвращается ошибка 500
        response = requests.post(
            f"{BASE_URL}{Endpoints.ORDERS}",
            json={"ingredients": [OrderData.get_invalid_ingredient_id()]},
            headers=UserData.get_auth_header(registered_user["access_token"]),
        )
        assert response.status_code == 500

