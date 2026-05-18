import allure
import pytest

from data import ErrorMessages, UserData
from helpers import get_unique_user_credentials, register_user_request


@allure.feature("Регистрация пользователя")
class TestUserRegister:
    @allure.title("Создание уникального пользователя")
    def test_register_unique_user(self, user_cleanup):
        credentials = get_unique_user_credentials()
        response = register_user_request(credentials)
        if response.status_code == 200:
            user_cleanup(response.json()["refreshToken"])
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["email"] == credentials["email"]
        assert data["user"]["name"] == credentials["name"]
        assert "accessToken" in data
        assert "refreshToken" in data

    @allure.title("Повторная регистрация с тем же email")
    def test_register_duplicate_user(self, registered_user):
        payload = {
            "email": registered_user["email"],
            "password": registered_user["password"],
            "name": registered_user["name"],
        }
        response = register_user_request(payload)
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.USER_ALREADY_EXISTS

    @allure.title("Регистрация без обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_register_missing_required_field(self, missing_field):
        payload = UserData.get_user_without_field(missing_field)
        response = register_user_request(payload)
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.REQUIRED_FIELDS
