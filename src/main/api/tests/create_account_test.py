import pytest
import requests

from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.login_user_request import LoginUserRequest


@pytest.mark.api
class TestAccount:

    def test_create_account_positive(self):
        login_user_request = LoginUserRequest(username="admin", password="123456")
        login_user_http_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=login_user_request.model_dump(),
            headers={"Content-Type": "application/json"}
        )

        assert login_user_http_response.status_code == 200
        admin_token = login_user_http_response.json()["token"]

        create_user_request = CreateUserRequest(username="user12", password="Pas!sw0rd", role="ROLE_USER")
        create_user_http_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user_http_response.status_code == 200
        create_user_response = CreateUserResponse(**create_user_http_response.json())
        assert create_user_request.username == create_user_response.username
        assert create_user_request.role == create_user_response.role

        login_user_request = LoginUserRequest(username="user12", password="Pas!sw0rd")
        login_user_http_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=login_user_request.model_dump(),
            headers={"Content-Type": "application/json"}
        )

        assert login_user_http_response.status_code == 200
        user_token = login_user_http_response.json()["token"]

        create_account_http_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert create_account_http_response.status_code == 201
