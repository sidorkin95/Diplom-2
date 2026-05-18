import allure

from data import ErrorMessages, LoginData
from helpers import login_user


@allure.feature("Логин пользователя")
class TestUserLogin:
    @allure.title("Логин существующего пользователя")
    def test_login_existing_user(self, registered_user):
        response = login_user(registered_user["email"], registered_user["password"])
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["email"] == registered_user["email"]
        assert "accessToken" in data
        assert "refreshToken" in data

    @allure.title("Логин с неверным email и паролем")
    def test_login_wrong_credentials(self):
        credentials = LoginData.get_wrong_credentials_payload()
        response = login_user(credentials["email"], credentials["password"])
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.WRONG_CREDENTIALS
