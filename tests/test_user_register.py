import allure
import pytest
import requests

from data import BASE_URL, Endpoints, ErrorMessages, UserData


@allure.feature("Регистрация пользователя")
class TestUserRegister:
    @allure.title("Создание уникального пользователя")
    def test_register_unique_user(self, new_user_credentials):
        # Тест проверяет успешную регистрацию нового уникального пользователя
        response = requests.post(
            f"{BASE_URL}{Endpoints.AUTH_REGISTER}",
            json=new_user_credentials,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["email"] == new_user_credentials["email"]
        assert data["user"]["name"] == new_user_credentials["name"]
        assert "accessToken" in data
        assert "refreshToken" in data

    @allure.title("Повторная регистрация с тем же email")
    def test_register_duplicate_user(self, registered_user):
        # Тест проверяет, что при попытке зарегистрировать существующего пользователя возвращается ошибка 403
        payload = {
            "email": registered_user["email"],
            "password": registered_user["password"],
            "name": registered_user["name"],
        }
        response = requests.post(
            f"{BASE_URL}{Endpoints.AUTH_REGISTER}",
            json=payload,
        )
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.USER_ALREADY_EXISTS

    @allure.title("Регистрация без обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_register_missing_required_field(self, missing_field):
        # Параметризованный тест проверяет регистрацию без каждого обязательного поля
        payload = UserData.get_user_without_field(missing_field)
        response = requests.post(
            f"{BASE_URL}{Endpoints.AUTH_REGISTER}",
            json=payload,
        )
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.REQUIRED_FIELDS
