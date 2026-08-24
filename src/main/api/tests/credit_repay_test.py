import pytest

from main.api.classes.api_manager import ApiManager
from main.api.models.credit_repay_request import CreditRepayRequest
from sqlalchemy.orm import Session

from main.api.db.crud.credit_crud import CreditCrudDb as Credit


@pytest.mark.api
class TestCreditRepay:

    def test_credit_repay_positive(self,db_session: Session, api_manager: ApiManager, credit_user, credit_account, credit):
        credit_repay_request = CreditRepayRequest(
            creditId=credit.creditId,
            accountId=credit_account.id,
            amount=5000
        )

        response = api_manager.user_steps.credit_repay(
            credit_repay_request,
            credit_user.username,
            credit_user.password
        )

        assert response.creditId == credit.creditId
        assert response.amountDeposited == credit_repay_request.amount

        credit_from_db = Credit.get_credit_by_id(db_session, credit.creditId)
        assert credit_from_db.balance == 0, 'Баланс кредита не обнулен после полного погашения'

    def test_credit_repay_negative_partial_payment(self, db_session: Session, api_manager: ApiManager, credit_user, credit_account, credit):
        credit_repay_request = CreditRepayRequest(
            creditId=credit.creditId,
            accountId=credit_account.id,
            amount=1000
        )

        balance_before = Credit.get_credit_by_id(db_session, credit.creditId).balance

        api_manager.user_steps.credit_repay_invalid(
            credit_repay_request,
            credit_user.username,
            credit_user.password
        )

        balance_after = Credit.get_credit_by_id(db_session, credit.creditId).balance

        assert balance_after == balance_before, 'Баланс кредита изменился после частичного погашения'