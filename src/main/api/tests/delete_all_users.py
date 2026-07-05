import requests


class TestAdminDeleteAllUsers:

    def test_delete_all_users_positive(self):
        # 1. login admin
        login_admin = requests.post(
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

        assert login_admin.status_code == 200
        admin_token = login_admin.json()["token"]

        # 2. delete all users
        delete_all_response = requests.delete(
            url="http://localhost:4111/api/admin/users",
            headers={
                "Authorization": f"Bearer {admin_token}"
            }
        )

        assert delete_all_response.status_code == 200
