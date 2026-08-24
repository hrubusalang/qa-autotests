import pytest
from sqlalchemy.orm import Session

from main.api.classes.api_manager import ApiManager
from main.api.db.crud.account_crud import AccountCrudDb as Account
from main.api.models.deposit_request import DepositRequest


@pytest.mark.api
class TestDeposit:

    def test_deposit_positive(self, db_session: Session, api_manager: ApiManager, create_user_request):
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

        account_from_db = Account.get_account_by_id(db_session, account_response.id)
        assert account_from_db.balance == deposit_request.amount, 'Баланс счета в БД не совпадает с суммой депозита'

    def test_deposit_negative_small_amount(self, db_session: Session, api_manager: ApiManager, create_user_request):
        account_response = api_manager.user_steps.create_account(create_user_request)

        deposit_request = DepositRequest(
            accountId=account_response.id,
            amount=10
        )

        balance_before = Account.get_account_by_id(db_session, account_response.id).balance

        api_manager.user_steps.deposit_invalid(
            deposit_request,
            create_user_request.username,
            create_user_request.password
        )

        balance_after = Account.get_account_by_id(db_session, account_response.id).balance

        assert balance_after == balance_before, 'Баланс счета изменился после неуспешного депозита'