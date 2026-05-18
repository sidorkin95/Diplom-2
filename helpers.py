import requests

from data import BASE_URL, Endpoints, UserData


def get_unique_user_credentials():
    return UserData.get_unique_user()


def get_auth_header(access_token):
    return UserData.get_auth_header(access_token)


def get_ingredients():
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


def register_user_request(credentials):
    return requests.post(
        f"{BASE_URL}{Endpoints.AUTH_REGISTER}",
        json=credentials,
    )


def register_user(credentials):
    response = register_user_request(credentials)
    if response.status_code != 200:
        return {}

    body = response.json()
    access_token = body.get("accessToken", "")
    if access_token and not access_token.startswith("Bearer "):
        access_token = f"Bearer {access_token}"

    return {
        "email": credentials["email"],
        "password": credentials["password"],
        "name": credentials["name"],
        "access_token": access_token,
        "refresh_token": body.get("refreshToken", ""),
    }


def login_user(email, password):
    return requests.post(
        f"{BASE_URL}{Endpoints.AUTH_LOGIN}",
        json={"email": email, "password": password},
    )


def logout_user(refresh_token):
    try:
        response = requests.post(
            f"{BASE_URL}{Endpoints.AUTH_LOGOUT}",
            json={"token": refresh_token},
        )
        return response.status_code == 200
    except requests.RequestException:
        return False


def create_order(ingredient_ids, access_token=None):
    kwargs = {"json": {"ingredients": ingredient_ids}}
    if access_token:
        kwargs["headers"] = get_auth_header(access_token)
    return requests.post(f"{BASE_URL}{Endpoints.ORDERS}", **kwargs)


def get_orders(access_token=None):
    kwargs = {}
    if access_token:
        kwargs["headers"] = get_auth_header(access_token)
    return requests.get(f"{BASE_URL}{Endpoints.ORDERS}", **kwargs)


def update_user(payload, access_token):
    return requests.patch(
        f"{BASE_URL}{Endpoints.AUTH_USER}",
        json=payload,
        headers=get_auth_header(access_token),
    )
