import uuid

import allure
import pytest
import requests

from data import BASE_URL, Endpoints, ErrorMessages, UpdateData
from helpers import update_user


@allure.feature("Изменение данных пользователя")
class TestUserUpdateAuthorized:
    @allure.title("Смена имени с авторизацией")
    def test_patch_name_with_auth(self, registered_user):
        new_name = f"Updated {uuid.uuid4().hex[:6]}"
        response = update_user({"name": new_name}, registered_user["access_token"])
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["name"] == new_name

    @allure.title("Смена email с авторизацией")
    def test_patch_email_with_auth(self, registered_user):
        new_email = f"renamed_{uuid.uuid4().hex[:8]}@test.ru"
        response = update_user({"email": new_email}, registered_user["access_token"])
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["email"] == new_email

    @allure.title("Смена пароля с авторизацией")
    def test_patch_password_with_auth(self, registered_user):
        new_password = f"newPw_{uuid.uuid4().hex[:8]}"
        response = update_user(
            {"password": new_password},
            registered_user["access_token"],
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True


@allure.feature("Изменение данных пользователя без авторизации")
class TestUserUpdateUnauthorized:
    @allure.title("Смена {field} без авторизации — ошибка 401")
    @pytest.mark.parametrize("field, payload_func", UpdateData.get_unauthorized_patch_params())
    def test_patch_without_token_returns_error(self, field, payload_func):
        response = requests.patch(
            f"{BASE_URL}{Endpoints.AUTH_USER}",
            json=payload_func(),
        )
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert data["message"] == ErrorMessages.NOT_AUTHORISED
