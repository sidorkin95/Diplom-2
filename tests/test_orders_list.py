import allure
import requests

from data import BASE_URL, Endpoints, ErrorMessages, UserData


@allure.feature("Список заказов пользователя")
class TestUserOrders:
    @allure.title("Получение заказов авторизованным пользователем")
    def test_get_orders_authorized(self, registered_user, ingredients):
        # Шаг 1: Создаём заказ, чтобы у пользователя точно были заказы
        ids = [ingredients["bun"], ingredients["sauce"]]
        create_response = requests.post(
            f"{BASE_URL}{Endpoints.ORDERS}",
            json={"ingredients": ids},
            headers=UserData.get_auth_header(registered_user["access_token"]),
        )
        assert create_response.status_code == 200
        created_order = create_response.json()
        created_order_number = created_order["order"]["number"]
        
        # Шаг 2: Получаем список заказов авторизованным пользователем
        response = requests.get(
            f"{BASE_URL}{Endpoints.ORDERS}",
            headers=UserData.get_auth_header(registered_user["access_token"]),
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "orders" in data
        assert isinstance(data["orders"], list)
        assert "total" in data
        assert isinstance(data["total"], int)
        assert "totalToday" in data
        assert isinstance(data["totalToday"], int)
        
        # Шаг 3: Проверяем, что созданный заказ есть в списке
        order_numbers = [order["number"] for order in data["orders"]]
        assert created_order_number in order_numbers
        
    
    @allure.title("Получение заказов без авторизации — ошибка")
    def test_get_orders_unauthorized(self):
        # Тест проверяет, что неавторизованный пользователь не может получить список заказов
        response = requests.get(
            f"{BASE_URL}{Endpoints.ORDERS}",
        )
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.NOT_AUTHORISED