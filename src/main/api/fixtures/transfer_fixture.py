import pytest

from main.api.generators.model_generator import RandomModelGenerator
from main.api.models.create_user_request import CreateUserRequest
from main.api.models.deposit_request import DepositRequest


@pytest.fixture
def transfer_users(api_manager):
    user_1 = RandomModelGenerator.generate(CreateUserRequest)
    user_2 = RandomModelGenerator.generate(CreateUserRequest)

    api_manager.admin_steps.create_user(user_1)
    api_manager.admin_steps.create_user(user_2)

    return user_1, user_2

@pytest.fixture
def transfer_accounts(api_manager, transfer_users):
    user_1, user_2 = transfer_users

    user_1_account = api_manager.user_steps.create_account(user_1)
    user_2_account = api_manager.user_steps.create_account(user_2)

    return user_1_account, user_2_account

@pytest.fixture
def funded_transfer_accounts(api_manager, transfer_users, transfer_accounts, transfer_deposit_amount):
    user_1, user_2 = transfer_users
    user_1_account, user_2_account = transfer_accounts

    deposit_request = DepositRequest(
        accountId=user_1_account.id,
        amount=transfer_deposit_amount
    )

    api_manager.user_steps.deposit(
        deposit_request,
        user_1.username,
        user_1.password
    )

    return user_1, user_2, user_1_account, user_2_account

@pytest.fixture
def transfer_deposit_amount():
    return 2000


@pytest.fixture
def transfer_amount():
    return 500

@pytest.fixture
def transfer_amount_less_than_min():
    return 499