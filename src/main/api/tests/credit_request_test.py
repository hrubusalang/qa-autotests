import pytest
from sqlalchemy.orm import Session

from main.api.classes.api_manager import ApiManager
from main.api.models.credit_request import CreditRequestRequest
from main.api.db.crud.credit_crud import CreditCrudDb as Credit


@pytest.mark.api
class TestCreditRequest:

    def test_credit_request_positive(self, db_session: Session, api_manager: ApiManager, credit_user, credit_account):
        credit_request = CreditRequestRequest(
            accountId=credit_account.id,
            amount=5000,
            termMonths=12
        )

        response = api_manager.user_steps.credit_request(
            credit_request,
            credit_user.username,
            credit_user.password
        )

        assert response.id == credit_account.id
        assert response.amount == credit_request.amount

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.amount == credit_request.amount, 'Сумма кредита в БД не совпадает с суммой запроса'

    def test_credit_request_negative_active_credit(self, db_session: Session, api_manager: ApiManager, credit_user, credit_account, credit):
        credit_request = CreditRequestRequest(
            accountId=credit_account.id,
            amount=5000,
            termMonths=12
        )

        balance_before = Credit.get_credit_by_id(db_session, credit.creditId).balance

        api_manager.user_steps.credit_request_invalid(
            credit_request,
            credit_user.username,
            credit_user.password
        )

        balance_after = Credit.get_credit_by_id(db_session, credit.creditId).balance

        assert balance_after == balance_before, 'Баланс активного кредита изменился после повторного запроса'