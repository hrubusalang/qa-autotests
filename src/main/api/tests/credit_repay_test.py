import pytest

from main.api.models.credit_repay_request import CreditRepayRequest
from main.api.models.credit_request import CreditRequestRequest
from main.api.models.credit_user_request import CreditUserRequest
from main.api.generators.model_generator import RandomModelGenerator


@pytest.mark.api
class TestCreditRepay:

    def test_credit_repay_positive(self, api_manager):
        credit_user_request = RandomModelGenerator.generate(CreditUserRequest)

        api_manager.admin_steps.create_user(credit_user_request)

        account_response = api_manager.user_steps.create_account(
            credit_user_request
        )

        credit_request = CreditRequestRequest(
            accountId=account_response.id,
            amount=5000,
            termMonths=12
        )

        credit_response = api_manager.user_steps.credit_request(
            credit_request,
            credit_user_request.username,
            credit_user_request.password
        )

        credit_repay_request = CreditRepayRequest(
            creditId=credit_response.creditId,
            accountId=account_response.id,
            amount=5000
        )

        repay_response = api_manager.user_steps.credit_repay(
            credit_repay_request,
            credit_user_request.username,
            credit_user_request.password
        )

        assert repay_response.creditId == credit_response.creditId
        assert repay_response.amountDeposited == credit_repay_request.amount

    def test_credit_repay_negative_partial_payment(self, api_manager):
        credit_user_request = RandomModelGenerator.generate(CreditUserRequest)

        api_manager.admin_steps.create_user(credit_user_request)

        account_response = api_manager.user_steps.create_account(
            credit_user_request
        )

        credit_request = CreditRequestRequest(
            accountId=account_response.id,
            amount=5000,
            termMonths=12
        )

        credit_response = api_manager.user_steps.credit_request(
            credit_request,
            credit_user_request.username,
            credit_user_request.password
        )

        credit_repay_request = CreditRepayRequest(
            creditId=credit_response.creditId,
            accountId=account_response.id,
            amount=1000
        )

        api_manager.user_steps.credit_repay_invalid(
            credit_repay_request,
            credit_user_request.username,
            credit_user_request.password
        )