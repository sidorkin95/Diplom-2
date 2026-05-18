import pytest

from helpers import (
    create_order,
    get_ingredients,
    get_unique_user_credentials,
    logout_user,
    register_user,
)


@pytest.fixture
def user_cleanup():
    refresh_tokens = []

    def add_user(refresh_token):
        if refresh_token:
            refresh_tokens.append(refresh_token)

    yield add_user

    for token in refresh_tokens:
        logout_user(token)


@pytest.fixture
def registered_user():
    credentials = get_unique_user_credentials()
    user_data = register_user(credentials)
    yield user_data
    if user_data.get("refresh_token"):
        logout_user(user_data["refresh_token"])


@pytest.fixture
def registered_user_with_order():
    credentials = get_unique_user_credentials()
    user_data = register_user(credentials)
    ingredients = get_ingredients()
    create_response = create_order(
        [ingredients["bun"], ingredients["sauce"]],
        user_data["access_token"],
    )
    create_response.raise_for_status()
    order_number = create_response.json()["order"]["number"]
    yield {**user_data, "order_number": order_number}
    if user_data.get("refresh_token"):
        logout_user(user_data["refresh_token"])
