import pytest
import requests

from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse


@pytest.mark.api
class TestCreateUser:
    def test_create_user_valid(self):
        login_user_request = LoginUserRequest(username="admin", password="123456")

        login_admin_http_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=login_user_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "accept": "application/json"
            }
        )
        assert login_admin_http_response.status_code == 200
        login_admin_response = LoginUserResponse(**login_admin_http_response.json())
        assert login_admin_response.user.username == "admin"
        assert login_admin_response.user.role == "ROLE_ADMIN"
        token = login_admin_http_response.json()["token"]

        create_user_request = CreateUserRequest(username="Max118", password="Pas!sw0rd", role="ROLE_USER")

        create_user_http_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_http_response.status_code == 200
        create_user_response = CreateUserResponse(**create_user_http_response.json())
        assert create_user_request.username == create_user_response.username
        assert create_user_request.role == create_user_response.role

    @pytest.mark.parametrize(
        "username,password",
        [
            ("abт", "Pas!sw0rd"),
            ("ab", "Pas!sw0rd"),
            ("abv!", "Pas!sw0rd"),
            ("Max1", "Pas!sw0rд"),
        ]
    )
    def test_create_user_invalid(self, username, password):
        login_user_request = LoginUserRequest(username="admin", password="123456")
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=login_user_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "accept": "application/json"
            }
        )

        token = login_admin_response.json()["token"]

        create_user_request = CreateUserRequest(username=username, password=password, role="ROLE_USER")

        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response.status_code == 400
