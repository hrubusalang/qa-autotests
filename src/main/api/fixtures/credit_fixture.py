import pytest

from main.api.models.credit_request import CreditRequestRequest
from main.api.models.credit_repay_request import CreditRepayRequest


@pytest.fixture
def credit_account(api_manager, credit_user):
    return api_manager.user_steps.create_account(
        credit_user
    )


@pytest.fixture
def credit(api_manager, credit_user, credit_account):
    credit_request = CreditRequestRequest(
        accountId=credit_account.id,
        amount=5000,
        termMonths=12
    )

    return api_manager.user_steps.credit_request(
        credit_request,
        credit_user.username,
        credit_user.password
    )


@pytest.fixture
def credit_repay_request(
    credit_user,
    credit_account,
    credit
):
    return CreditRepayRequest(
        creditId=credit.creditId,
        accountId=credit_account.id,
        amount=5000
    )

@pytest.fixture
def credit_repay_partial_request(
    credit_user,
    credit_account,
    credit
):
    return CreditRepayRequest(
        creditId=credit.creditId,
        accountId=credit_account.id,
        amount=1000
    )