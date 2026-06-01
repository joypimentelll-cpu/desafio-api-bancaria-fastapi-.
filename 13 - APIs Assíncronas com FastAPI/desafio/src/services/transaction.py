from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from src.exceptions import AccountNotFoundError, BusinessError
from src.models.account import accounts
from src.models.transaction import transactions
from src.schemas.transaction import TransactionIn, TransactionType
from datetime import datetime, timezone

class TransactionService:
    async def read_all(self, db: AsyncSession, account_id: int, limit: int = 10, skip: int = 0):
        query = select(transactions).where(transactions.c.account_id == account_id).limit(limit).offset(skip)
        result = await db.execute(query)
        return result.mappings().all()

    async def create(self, db: AsyncSession, transaction: TransactionIn):
        query = select(accounts).where(accounts.c.id == transaction.account_id)
        result = await db.execute(query)
        account = result.mappings().first()
        
        if not account:
            raise AccountNotFoundError

        if transaction.type == TransactionType.WITHDRAWAL or transaction.type == "withdrawal":
            balance = float(account.balance) - transaction.amount
            if balance < 0:
                raise BusinessError("Operation not carried out due to lack of balance")
        else:
            balance = float(account.balance) + transaction.amount

        now_aware = datetime.now(timezone.utc)
        insert_query = transactions.insert().values(
            account_id=transaction.account_id,
            type=transaction.type,
            amount=transaction.amount,
            created_at=now_aware
        )
        await db.execute(insert_query)

        update_query = update(accounts).where(accounts.c.id == transaction.account_id).values(balance=balance)
        await db.execute(update_query)
        
        await db.commit()
        
        return {"status": "Transaction completed successfully", "new_balance": balance}
