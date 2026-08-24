from sqlalchemy.orm import Session
from main.api.db.models.transfer_table import Transaction


class TransactionCrudDb:

    @staticmethod
    def get_transaction_by_accounts(db: Session, from_account_id: int, to_account_id: int, amount: float) -> Transaction | None:
        return db.query(Transaction).filter_by(
            from_account_id=from_account_id,
            to_account_id=to_account_id,
            amount=amount
        ).first()