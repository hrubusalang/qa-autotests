import pytest

from main.api.models.deposit_request import DepositRequest


@pytest.mark.api
class TestDeposit:

    def test_deposit_positive(self, api_manager, create_user_request):
        account_response = api_manager.user_steps.create_account(create_user_request)

        deposit_request = DepositRequest(
            accountId=account_response.id,
            amount=1500
        )

        deposit_response = api_manager.user_steps.deposit(
            deposit_request,
            create_user_request.username,
            create_user_request.password
        )

        assert deposit_request.amount == deposit_response.balance

    def test_deposit_negative_small_amount(self, api_manager, create_user_request):
        account_response = api_manager.user_steps.create_account(create_user_request)

        deposit_request = DepositRequest(
            accountId=account_response.id,
            amount=10
        )

        api_manager.user_steps.deposit_invalid(
            deposit_request,
            create_user_request.username,
            create_user_request.password
        )