import requests

from data import BASE_URL, Endpoints


def register_user(credentials):
    # Регистрирует нового пользователя через API
    # При успехе возвращает словарь с email, password, name, access_token, refresh_token
    # При ошибке возвращает пустой словарь
    response = requests.post(
        f"{BASE_URL}{Endpoints.AUTH_REGISTER}",
        json=credentials,
    )
    if response.status_code != 200:
        return {}

    body = response.json()
    access_token = body.get("accessToken", "")
    refresh_token = body.get("refreshToken", "")
    
    return {
        "email": credentials["email"],
        "password": credentials["password"],
        "name": credentials["name"],
        "access_token": access_token,
        "refresh_token": refresh_token,
    }


def logout_user(refresh_token):
    # Выполняет выход пользователя из системы
    # Используется для очистки тестовых данных после выполнения теста
    # Возвращает True если выход успешен, иначе False
    try:
        response = requests.post(
            f"{BASE_URL}{Endpoints.AUTH_LOGOUT}",
            json={"token": refresh_token},
        )
        return response.status_code == 200
    except:
        return False