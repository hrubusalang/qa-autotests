import pytest
import requests


@pytest.mark.api
class TestDeposit:

    def test_deposit_positive(self):
        # 1. login admin
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "admin",
                "password": "123456"
            },
            headers={
                "Content-Type": "application/json",
                "accept": "application/json"
            }
        )

        assert login_admin_response.status_code == 200, login_admin_response.text
        admin_token = login_admin_response.json()["token"]

        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "depositUser",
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
            json={
                "username": "depositUser",
                "password": "Pas!sw0rd"
            },
            headers={
                "Content-Type": "application/json",
                "accept": "application/json"
            }
        )

        assert login_user_response.status_code == 200
        user_token = login_user_response.json()["token"]

        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert create_account_response.status_code == 201

        account_id = create_account_response.json()["id"]

        deposit_response = requests.post(
            url="http://localhost:4111/api/account/deposit",
            json={
                "accountId": account_id,
                "amount": 1500
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert deposit_response.status_code == 200, deposit_response.text
        assert deposit_response.json()["balance"] >= 1500

    def test_deposit_negative_small_amount(self):
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "admin",
                "password": "123456"
            },
            headers={
                "Content-Type": "application/json",
                "accept": "application/json"
            }
        )

        admin_token = login_admin_response.json()["token"]

        # create user
        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "depositUser2",
                "password": "Pas!sw0rd",
                "role": "ROLE_USER"
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user_response.status_code == 200

        # login user
        login_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "depositUser2",
                "password": "Pas!sw0rd"
            },
            headers={
                "Content-Type": "application/json",
                "accept": "application/json"
            }
        )

        assert login_user_response.status_code == 200

        user_token = login_user_response.json()["token"]

        # create account
        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert create_account_response.status_code == 201

        account_id = create_account_response.json()["id"]

        deposit_response = requests.post(
            url="http://localhost:4111/api/account/deposit",
            json={
                "accountId": account_id,
                "amount": 10
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert deposit_response.status_code == 400
