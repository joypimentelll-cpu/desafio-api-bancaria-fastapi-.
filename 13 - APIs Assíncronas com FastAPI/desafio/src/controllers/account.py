from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db_session  # Injeta nossa sessão assíncrona
from src.schemas.account import AccountIn
from src.security import login_required
from src.services.account import AccountService

router = APIRouter(prefix="/accounts", dependencies=[Depends(login_required)])

service = AccountService()


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_account(
    account: AccountIn, 
    db: AsyncSession = Depends(get_db_session)  # Injeta a sessão assíncrona
):
    return await service.create(db=db, account=account)
