import pytest
from sqlalchemy.orm import Session

from main.api.classes.api_manager import ApiManager
from main.api.db.crud.account_crud import AccountCrudDb as Account
from main.api.models.create_user_request import CreateUserRequest
from main.api.db.crud.user_crud import UserCrudDb as User


@pytest.mark.api
class TestCreateAccount:

    def test_create_account(self,db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(create_user_request)

        assert response.balance == 0

        account_from_db = Account.get_account_by_id(db_session, response.id)
        assert account_from_db.id == response.id, 'Аккаунт не создан, id аккаунта нет в БД'
        assert account_from_db.balance is not None, 'Поле баланса для созданного аккаунта отсутствует в БД'

    def test_create_account_negative_third_account(self, db_session: Session, api_manager: ApiManager, two_user_accounts):
        api_manager.user_steps.create_account_invalid(two_user_accounts)

        user_from_db = User.get_user_by_username(db_session, two_user_accounts.username)
        accounts_from_db = Account.get_accounts_by_user_id(db_session, user_from_db.id)

        assert len(accounts_from_db) == 2, 'Счет создан, ошибка'
