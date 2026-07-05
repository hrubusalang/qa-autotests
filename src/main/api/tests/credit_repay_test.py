import pytest
import requests

from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_request import CreditRequestRequest
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse


@pytest.mark.api
class TestCreditRepay:
    def test_credit_repay_positive(self):
        login_user_request = LoginUserRequest(username="admin", password="123456")

        login_admin_http_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=login_user_request.model_dump(),
            headers={"Content-Type": "application/json"}
        )

        assert login_admin_http_response.status_code == 200
        assert login_admin_http_response.status_code == 200
        login_admin_response = LoginUserResponse(**login_admin_http_response.json())
        assert login_admin_response.user.username == "admin"
        assert login_admin_response.user.role == "ROLE_ADMIN"

        admin_token = login_admin_http_response.json()["token"]

        create_user_request = CreateUserRequest(username="Max1181", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")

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

        login_user_request = LoginUserRequest(username="Max1181", password="Pas!sw0rd")
        login_user_http_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=login_user_request.model_dump(),
            headers={"Content-Type": "application/json"}
        )

        assert login_user_http_response.status_code == 200
        user_token = login_user_http_response.json()["token"]

        create_account_http_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={"Authorization": f"Bearer {user_token}"}
        )

        assert create_account_http_response.status_code == 200

        account_id = create_account_http_response.json()["id"]

        credit_request = CreditRequestRequest(accountId=account_id, amount=5000, termMonths=12)

        credit_request_http_response = requests.post(
            url="http://localhost:4111/api/credit/request",
            json=credit_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert credit_request_http_response.status_code == 200

        credit_id = credit_request_http_response.json()["creditId"]

        credit_repay_request = CreditRepayRequest(creditId=credit_id, accountId=account_id, amount=5000)
        credit_repay_http_response = requests.post(
            url="http://localhost:4111/api/credit/repay",
            json=credit_repay_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert credit_repay_http_response.status_code == 200

    def test_credit_repay_negative_partial_payment(self):
        login_admin_http_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={"username": "admin", "password": "123456"},
            headers={"Content-Type": "application/json"}
        )

        assert login_admin_http_response.status_code == 200
        admin_token = login_admin_http_response.json()["token"]

        create_user_http_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "mike",
                "password": "Pas!sw0rd",
                "role": "ROLE_CREDIT_SECRET"
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user_http_response.status_code == 200

        login_user_http_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={"username": "mike", "password": "Pas!sw0rd"},
            headers={"Content-Type": "application/json"}
        )

        assert login_user_http_response.status_code == 200
        user_token = login_user_http_response.json()["token"]

        create_account_http_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={"Authorization": f"Bearer {user_token}"}
        )

        assert create_account_http_response.status_code == 201
        account_id = create_account_http_response.json()["id"]

        credit_request_http_response = requests.post(
            url="http://localhost:4111/api/credit/request",
            json={
                "accountId": account_id,
                "amount": 5000,
                "termMonths": 12
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert credit_request_http_response.status_code == 201
        credit_id = credit_request_http_response.json()["creditId"]

        repay_http_response = requests.post(
            url="http://localhost:4111/api/credit/repay",
            json={
                "creditId": credit_id,
                "accountId": account_id,
                "amount": 1000
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert repay_http_response.status_code == 422
