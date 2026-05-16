import allure
import requests

from data import BASE_URL, Endpoints, ErrorMessages, LoginData


@allure.feature("Логин пользователя")
class TestUserLogin:
    @allure.title("Логин существующего пользователя")
    def test_login_existing_user(self, registered_user):
        # Тест проверяет успешный вход существующего пользователя
        response = requests.post(
            f"{BASE_URL}{Endpoints.AUTH_LOGIN}",
            json={
                "email": registered_user["email"],
                "password": registered_user["password"],
            },
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["email"] == registered_user["email"]
        assert "accessToken" in data
        assert "refreshToken" in data

    @allure.title("Логин с неверным email и паролем")
    def test_login_wrong_credentials(self):
        # Тест проверяет, что при неверных учётных данных возвращается ошибка 401
        response = requests.post(
            f"{BASE_URL}{Endpoints.AUTH_LOGIN}",
            json=LoginData.get_wrong_credentials_payload(),
        )
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.WRONG_CREDENTIALS
