import pytest

from main.api.generators.model_generator import RandomModelGenerator
from main.api.models.create_user_request import CreateUserRequest
from main.api.models.deposit_request import DepositRequest
from main.api.models.transfer_request import TransferRequest


@pytest.mark.api
class TestTransfer:

    def test_transfer_positive(self, api_manager, create_user_request):
        user_1 = create_user_request
        user_2 = RandomModelGenerator.generate(CreateUserRequest)

        api_manager.admin_steps.create_user(user_2)

        user_1_account = api_manager.user_steps.create_account(user_1)
        user_2_account = api_manager.user_steps.create_account(user_2)

        deposit_request = DepositRequest(
            accountId=user_1_account.id,
            amount=2000
        )

        api_manager.user_steps.deposit(
            deposit_request,
            user_1.username,
            user_1.password
        )

        transfer_request = TransferRequest(
            fromAccountId=user_1_account.id,
            toAccountId=user_2_account.id,
            amount=500
        )

        response = api_manager.user_steps.transfer(
            transfer_request,
            user_1.username,
            user_1.password
        )

        assert response.fromAccountId == user_1_account.id
        assert response.toAccountId == user_2_account.id
        assert response.fromAccountIdBalance == 1500

    def test_transfer_negative_insufficient_funds(self, api_manager, create_user_request):
        user = create_user_request

        account_1 = api_manager.user_steps.create_account(user)
        account_2 = api_manager.user_steps.create_account(user)

        transfer_request = TransferRequest(
            fromAccountId=account_1.id,
            toAccountId=account_2.id,
            amount=500
        )

        api_manager.user_steps.transfer_invalid(
            transfer_request,
            user.username,
            user.password
        )