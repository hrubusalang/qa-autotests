import pytest

from main.api.generators.model_generator import RandomModelGenerator
from main.api.models.credit_request import CreditRequestRequest
from main.api.models.credit_user_request import CreditUserRequest


@pytest.mark.api
class TestCreditRequest:

    def test_credit_request_positive(self, api_manager):
        create_user_request = RandomModelGenerator.generate(CreditUserRequest)

        api_manager.admin_steps.create_user(create_user_request)

        account_response = api_manager.user_steps.create_account(
            create_user_request
        )

        credit_request = CreditRequestRequest(
            accountId=account_response.id,
            amount=5000,
            termMonths=12
        )

        response = api_manager.user_steps.credit_request(
            credit_request,
            create_user_request.username,
            create_user_request.password
        )

        assert response.id == account_response.id
        assert response.amount == credit_request.amount
        assert response.termMonths == credit_request.termMonths
        assert response.balance == credit_request.amount

    def test_credit_request_negative_role_user(self, api_manager, create_user_request):
        account_response = api_manager.user_steps.create_account(
            create_user_request
        )

        credit_request = CreditRequestRequest(
            accountId=account_response.id,
            amount=5000,
            termMonths=12
        )

        api_manager.user_steps.credit_request_invalid(
            credit_request,
            create_user_request.username,
            create_user_request.password
        )