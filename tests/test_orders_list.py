import allure

from data import ErrorMessages
from helpers import get_orders


@allure.feature("Список заказов пользователя")
class TestUserOrders:
    @allure.title("Получение заказов авторизованным пользователем")
    def test_get_orders_authorized(self, registered_user_with_order):
        response = get_orders(registered_user_with_order["access_token"])
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["orders"], list)

    @allure.title("Созданный заказ присутствует в списке заказов")
    def test_get_orders_contains_created_order(self, registered_user_with_order):
        response = get_orders(registered_user_with_order["access_token"])
        assert response.status_code == 200
        order_numbers = [order["number"] for order in response.json()["orders"]]
        assert registered_user_with_order["order_number"] in order_numbers

    @allure.title("Получение заказов без авторизации — ошибка")
    def test_get_orders_unauthorized(self):
        response = get_orders()
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.NOT_AUTHORISED
