import pytest
import requests


@pytest.mark.api
class TestTransfer:

    def test_transfer_positive(self):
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

        assert login_admin_response.status_code == 200

        admin_token = login_admin_response.json()["token"]

        create_user1_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "max",
                "password": "Pas!sw0rd",
                "role": "ROLE_USER"
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user1_response.status_code == 200

        create_user2_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "alex",
                "password": "Pas!sw0rd",
                "role": "ROLE_USER"
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert create_user2_response.status_code == 200

        login_user1_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "max",
                "password": "Pas!sw0rd"
            },
            headers={
                "Content-Type": "application/json",
                "accept": "application/json"
            }
        )

        assert login_user1_response.status_code == 200
        user1_token = login_user1_response.json()["token"]

        login_user2_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "alex",
                "password": "Pas!sw0rd"
            },
            headers={
                "Content-Type": "application/json",
                "accept": "application/json"
            }
        )

        assert login_user2_response.status_code == 200
        user2_token = login_user2_response.json()["token"]

        user1_create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={"Authorization": f"Bearer {user1_token}"}
        )

        assert user1_create_account_response.status_code == 201
        user1_account_id = user1_create_account_response.json()["id"]

        user2_create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={"Authorization": f"Bearer {user2_token}"}
        )

        assert user2_create_account_response.status_code == 201
        user2_account_id = user2_create_account_response.json()["id"]

        deposit = requests.post(
            url="http://localhost:4111/api/account/deposit",
            json={
                "accountId": user1_account_id,
                "amount": 2000
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user1_token}"
            }
        )

        assert deposit.status_code == 200, deposit.text

        transfer = requests.post(
            url="http://localhost:4111/api/account/transfer",
            json={
                "fromAccountId": user1_account_id,
                "toAccountId": user2_account_id,
                "amount": 500
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user1_token}"
            }
        )

        assert transfer.status_code == 200, transfer.text

    def test_transfer_negative_insufficient_funds(self):
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={"username": "admin", "password": "123456"},
            headers={"Content-Type": "application/json"}
        )

        admin_token = login_admin_response.json()["token"]

        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "ivan",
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
            json={"username": "ivan", "password": "Pas!sw0rd"},
            headers={"Content-Type": "application/json"}
        )

        user_token = login_user_response.json()["token"]

        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={"Authorization": f"Bearer {user_token}"}
        )

        account_id = create_account_response.json()["id"]

        transfer_response = requests.post(
            url="http://localhost:4111/api/account/transfer",
            json={
                "fromAccountId": account_id,
                "toAccountId": account_id,
                "amount": 500
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {user_token}"
            }
        )

        assert transfer_response.status_code == 400
