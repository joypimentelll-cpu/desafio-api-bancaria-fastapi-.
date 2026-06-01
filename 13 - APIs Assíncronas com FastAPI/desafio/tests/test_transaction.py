import pytest
from unittest.mock import AsyncMock, MagicMock
from src.services.transaction import TransactionService
from src.schemas.transaction import TransactionIn, TransactionType
from src.exceptions import BusinessError

@pytest.mark.asyncio
async def test_saque_maior_que_saldo_deve_lancar_erro():
    db_mock = AsyncMock()
    
    account_mock = MagicMock()
    account_mock.balance = 100.00
    
    result_mock = MagicMock()
    result_mock.mappings().first.return_value = account_mock
    db_mock.execute.return_value = result_mock
    
    dados_saque = TransactionIn(
        account_id=1,
        type=TransactionType.WITHDRAWAL,
        amount=150.00
    )
    
    service = TransactionService()
    
    with pytest.raises(BusinessError) as exc_info:
        await service.create(db=db_mock, transaction=dados_saque)
        
    assert "lack of balance" in str(exc_info.value)
