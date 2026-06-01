from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.models.account import accounts
from src.schemas.account import AccountIn

class AccountService:
    async def create(self, db: AsyncSession, account: AccountIn):
        # Cria a conta inserindo o user_id e o saldo inicial
        insert_query = accounts.insert().values(
            user_id=account.user_id,
            balance=account.balance
        )
        result = await db.execute(insert_query)
        await db.commit()
        
        return {"status": "Account created successfully", "user_id": account.user_id}
