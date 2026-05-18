import uuid


BASE_URL = "https://stellarburgers.education-services.ru"


class Endpoints:
    INGREDIENTS = "/api/ingredients"
    AUTH_REGISTER = "/api/auth/register"
    AUTH_LOGIN = "/api/auth/login"
    AUTH_LOGOUT = "/api/auth/logout"
    AUTH_USER = "/api/auth/user"
    ORDERS = "/api/orders"


class ErrorMessages:
    USER_ALREADY_EXISTS = "User already exists"
    REQUIRED_FIELDS = "Email, password and name are required fields"
    WRONG_CREDENTIALS = "email or password are incorrect"
    NOT_AUTHORISED = "You should be authorised"
    INGREDIENT_IDS_REQUIRED = "Ingredient ids must be provided"
    INCORRECT_IDS = "One or more ids provided are incorrect"


class UserData:
    @staticmethod
    def get_unique_user():
        suffix = uuid.uuid4().hex[:12]
        return {
            "email": f"auto_{suffix}@test.ru",
            "password": "pass12345",
            "name": f"User {suffix}",
        }

    @staticmethod
    def get_user_without_field(missing_field):
        payload = UserData.get_unique_user()
        del payload[missing_field]
        return payload

    @staticmethod
    def get_auth_header(access_token):
        if access_token and not access_token.startswith("Bearer "):
            return {"Authorization": f"Bearer {access_token}"}
        return {"Authorization": access_token}


class LoginData:
    @staticmethod
    def get_wrong_credentials_payload():
        return {
            "email": f"nonexistent_{uuid.uuid4().hex}@test.ru",
            "password": "wrongpassword999",
        }


class UpdateData:
    @staticmethod
    def get_unauthorized_patch_params():
        return [
            ("имени", lambda: {"name": f"NoAuth {uuid.uuid4().hex[:6]}"}),
            ("email", lambda: {"email": f"noauth_{uuid.uuid4().hex[:8]}@test.ru"}),
            ("пароля", lambda: {"password": f"secret_{uuid.uuid4().hex[:8]}"}),
        ]


class OrderData:
    @staticmethod
    def get_invalid_ingredient_id():
        return uuid.uuid4().hex[:24]
