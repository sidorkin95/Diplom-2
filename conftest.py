import pytest

from data import TestData, UserData
from helpers import register_user, logout_user


@pytest.fixture(scope="function")
def ingredients():
    # Фикстура, которая получает ID ингредиентов
    return TestData.get_ingredients()


@pytest.fixture
def new_user_credentials():
    # Фикстура, которая генерирует уникальные учётные данные для нового пользователя
    return UserData.get_unique_user()


@pytest.fixture
def registered_user(new_user_credentials):
    # Фикстура, которая создаёт пользователя перед тестом и удаляет после
    user_data = register_user(new_user_credentials)
    
    # Форматирование токена: добавляем Bearer если нужно
    if user_data and "access_token" in user_data:
        if user_data["access_token"] and not user_data["access_token"].startswith("Bearer "):
            user_data["access_token"] = f"Bearer {user_data['access_token']}"
    
    # Возвращаем данные пользователя для использования в тесте
    yield user_data
    
    # Очистка после теста: выполняем выход из системы
    if user_data and "refresh_token" in user_data:
        logout_user(user_data["refresh_token"])
        