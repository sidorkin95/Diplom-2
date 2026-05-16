import uuid
import requests

BASE_URL = "https://stellarburgers.education-services.ru"


class Endpoints:
    # Хранит все эндпоинты API для использования в тестах
    INGREDIENTS = "/api/ingredients"
    AUTH_REGISTER = "/api/auth/register"
    AUTH_LOGIN = "/api/auth/login"
    AUTH_LOGOUT = "/api/auth/logout"
    AUTH_USER = "/api/auth/user"
    ORDERS = "/api/orders"


class ErrorMessages:
    # Хранит ожидаемые сообщения об ошибках от API для проверки в тестах
    USER_ALREADY_EXISTS = "User already exists"
    REQUIRED_FIELDS = "Email, password and name are required fields"
    WRONG_CREDENTIALS = "email or password are incorrect"
    NOT_AUTHORISED = "You should be authorised"
    INGREDIENT_IDS_REQUIRED = "Ingredient ids must be provided"
    INCORRECT_IDS = "One or more ids provided are incorrect"


class UserData:
    @staticmethod
    def get_unique_user():
        # Генерирует уникальные данные пользователя с помощью uuid
        # Используется для создания нового пользователя в тестах
        suffix = uuid.uuid4().hex[:12]
        return {
            "email": f"auto_{suffix}@test.ru",
            "password": "pass12345",
            "name": f"User {suffix}",
        }

    @staticmethod
    def get_user_without_field(missing_field):
        # Создаёт пользователя, у которого удалено одно обязательное поле
        # Используется для тестирования валидации обязательных полей
        payload = UserData.get_unique_user()
        del payload[missing_field]
        return payload

    @staticmethod
    def get_auth_header(access_token):
        # Формирует заголовок Authorization для запросов к API
        # Добавляет префикс "Bearer " если его нет
        if access_token and not access_token.startswith("Bearer "):
            return {"Authorization": f"Bearer {access_token}"}
        return {"Authorization": access_token}


class LoginData:
    @staticmethod
    def get_wrong_credentials_payload():
        # Генерирует неверные учётные данные для теста негативного сценария логина
        return {
            "email": f"nonexistent_{uuid.uuid4().hex}@test.ru",
            "password": "wrongpassword999",
        }


class UpdateData:
    @staticmethod
    def get_unauthorized_patch_params():
        # Возвращает параметры для параметризованного теста изменения данных без авторизации
        return [
            ("имени", lambda: {"name": f"NoAuth {uuid.uuid4().hex[:6]}"}),
            ("email", lambda: {"email": f"noauth_{uuid.uuid4().hex[:8]}@test.ru"}),
            ("пароля", lambda: {"password": f"secret_{uuid.uuid4().hex[:8]}"}),
        ]


class OrderData:
    @staticmethod
    def get_invalid_ingredient_id():
        # Генерирует несуществующий хеш ингредиента для теста с неверными данными
        return uuid.uuid4().hex[:24]


class TestData:
    @staticmethod
    def get_ingredients():
        # Выполняет запрос к API для получения ID ингредиентов
        # Возвращает словарь с ID булки, соуса и начинки
        response = requests.get(f"{BASE_URL}{Endpoints.INGREDIENTS}")
        response.raise_for_status()
        data = response.json()["data"]
        buns = [item["_id"] for item in data if item["type"] == "bun"]
        sauces = [item["_id"] for item in data if item["type"] == "sauce"]
        mains = [item["_id"] for item in data if item["type"] == "main"]
        assert buns, "Нужен хотя бы один тип bun"
        assert sauces, "Нужен хотя бы один тип sauce"
        main_id = mains[0] if mains else sauces[-1]
        return {"bun": buns[0], "sauce": sauces[0], "main": main_id}