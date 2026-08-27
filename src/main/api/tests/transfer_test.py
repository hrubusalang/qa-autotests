import pytest
from sqlalchemy.orm import Session

from main.api.classes.api_manager import ApiManager
from main.api.db.crud.transfer_crud import TransactionCrudDb as Transaction
from main.api.models.transfer_request import TransferRequest


@pytest.mark.api
class TestTransfer:

    def test_transfer_positive(
            self,
            db_session: Session,
            api_manager: ApiManager,
            funded_transfer_accounts,
            transfer_amount,
            transfer_deposit_amount
    ):
        user_1, user_2, user_1_account, user_2_account = funded_transfer_accounts

        transfer_request = TransferRequest(
            fromAccountId=user_1_account.id,
            toAccountId=user_2_account.id,
            amount=transfer_amount
        )

        response = api_manager.user_steps.transfer(
            transfer_request,
            user_1.username,
            user_1.password
        )

        assert response.fromAccountId == user_1_account.id, 'ID счета отправителя не совпадает'
        assert response.toAccountId == user_2_account.id, 'ID счета получателя не совпадает'
        assert response.fromAccountIdBalance == transfer_deposit_amount - transfer_amount, 'Баланс счета отправителя не соответствует ожидаемому'

        transaction_from_db = Transaction.get_transaction_by_accounts(
            db_session,
            user_1_account.id,
            user_2_account.id,
            transfer_request.amount
        )

        assert transaction_from_db is not None, 'Транзакция перевода не найдена в БД'
        assert transaction_from_db.from_account_id == user_1_account.id, 'Счет отправителя в БД не совпадает'
        assert transaction_from_db.to_account_id == user_2_account.id, 'Счет получателя в БД не совпадает'
        assert transaction_from_db.amount == transfer_request.amount, 'Сумма перевода в БД не совпадает'

    def test_transfer_negative_amount_less_than_min(
            self,
            db_session: Session,
            api_manager: ApiManager,
            funded_transfer_accounts,
            transfer_amount_less_than_min
    ):
        user_1, _, user_1_account, user_2_account = funded_transfer_accounts

        transfer_request = TransferRequest(
            fromAccountId=user_1_account.id,
            toAccountId=user_2_account.id,
            amount=transfer_amount_less_than_min
        )

        api_manager.user_steps.transfer_invalid(
            transfer_request,
            user_1.username,
            user_1.password
        )

        transaction_from_db = Transaction.get_transaction_by_accounts(
            db_session,
            user_1_account.id,
            user_2_account.id,
            transfer_request.amount
        )

        assert transaction_from_db is None, 'Транзакция была создана в БД после неуспешного перевода'