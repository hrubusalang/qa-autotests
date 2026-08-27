import pytest

from main.api.classes.api_manager import ApiManager
from main.api.models.create_user_request import CreateUserRequest


@pytest.fixture
def two_user_accounts(api_manager: ApiManager, create_user_request: CreateUserRequest):
    api_manager.user_steps.create_account(create_user_request)
    api_manager.user_steps.create_account(create_user_request)
    return create_user_request

@pytest.fixture
def deposit_account(api_manager: ApiManager, create_user_request: CreateUserRequest):
    return api_manager.user_steps.create_account(create_user_request)

@pytest.fixture
def deposit_amount():
    return 1500


@pytest.fixture
def deposit_small_amount():
    return 10