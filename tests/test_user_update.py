import uuid

import allure
import pytest
import requests

from data import BASE_URL, Endpoints, ErrorMessages, UpdateData, UserData


@allure.feature("Изменение данных пользователя")
class TestUserUpdateAuthorized:
    @allure.title("Смена имени с авторизацией")
    def test_patch_name_with_auth(self, registered_user):
        # Тест проверяет успешное изменение имени авторизованным пользователем
        new_name = f"Updated {uuid.uuid4().hex[:6]}"
        response = requests.patch(
            f"{BASE_URL}{Endpoints.AUTH_USER}",
            json={"name": new_name},
            headers=UserData.get_auth_header(registered_user["access_token"]),
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["name"] == new_name

    @allure.title("Смена email с авторизацией")
    def test_patch_email_with_auth(self, registered_user):
        # Тест проверяет успешное изменение email авторизованным пользователем
        new_email = f"renamed_{uuid.uuid4().hex[:8]}@test.ru"
        response = requests.patch(
            f"{BASE_URL}{Endpoints.AUTH_USER}",
            json={"email": new_email},
            headers=UserData.get_auth_header(registered_user["access_token"]),
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["email"] == new_email

    @allure.title("Смена пароля с авторизацией")
    def test_patch_password_with_auth(self, registered_user):
        # Тест проверяет успешное изменение пароля авторизованным пользователем
        # Дополнительно проверяет, что новый пароль работает при логине
        new_password = f"newPw_{uuid.uuid4().hex[:8]}"
        response = requests.patch(
            f"{BASE_URL}{Endpoints.AUTH_USER}",
            json={"password": new_password},
            headers=UserData.get_auth_header(registered_user["access_token"]),
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        
        # Проверяем, что новый пароль работает
        login = requests.post(
            f"{BASE_URL}{Endpoints.AUTH_LOGIN}",
            json={"email": registered_user["email"], "password": new_password},
        )
        assert login.status_code == 200
        assert login.json()["success"] is True


@allure.feature("Изменение данных пользователя без авторизации")
class TestUserUpdateUnauthorized:
    @allure.title("Смена {field} без авторизации — ошибка 401")
    @pytest.mark.parametrize("field, payload_func", UpdateData.get_unauthorized_patch_params())
    def test_patch_without_token_returns_error(self, field, payload_func):
        # Параметризованный тест проверяет, что изменение любого поля без авторизации вызывает ошибку 401
        response = requests.patch(
            f"{BASE_URL}{Endpoints.AUTH_USER}",
            json=payload_func(),
        )
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.NOT_AUTHORISED
        