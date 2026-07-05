import pytest
import requests


@pytest.mark.api
class TestCreditRequest:

    def test_credit_request_positive(self):
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={"username": "admin", "password": "123456"},
            headers={"Content-Type": "application/json"}
        )

        admin_token = login_admin_response.json()["token"]

        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "max1",
                "password": "Pas!sw0rd",
                "role": "ROLE_CREDIT_SECRET"
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user_response.status_code == 200

        login_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={"username": "max1", "password": "Pas!sw0rd"},
            headers={"Content-Type": "application/json"}
        )

        user_token = login_user_response.json()["token"]

        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={"Authorization": f"Bearer {user_token}"}
        )

        account_id = create_account_response.json()["id"]

        credit_request_response = requests.post(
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

        assert credit_request_response.status_code == 201

    def test_credit_request_negative_role_user(self):
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={"username": "admin", "password": "123456"},
            headers={"Content-Type": "application/json"}
        )

        admin_token = login_admin_response.json()["token"]

        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "alex2",
                "password": "Pas!sw0rd",
                "role": "ROLE_USER"
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user_response.status_code == 200

        login_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={"username": "alex2", "password": "Pas!sw0rd"},
            headers={"Content-Type": "application/json"}
        )

        user_token = login_user_response.json()["token"]

        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={"Authorization": f"Bearer {user_token}"}
        )

        account_id = create_account_response.json()["id"]

        credit_request_response = requests.post(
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

        assert credit_request_response.status_code == 403
