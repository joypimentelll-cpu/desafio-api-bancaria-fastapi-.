from enum import Enum
from pydantic import BaseModel, PositiveFloat, AwareDatetime

class TransactionType(Enum):
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"

class TransactionIn(BaseModel):
    account_id: int
    type: TransactionType
    amount: PositiveFloat

    class Config:
        use_enum_values = True

# MELHORIA: Schema de saída contendo a data obrigatoriamente com fuso horário
class TransactionOut(BaseModel):
    id: int
    account_id: int
    type: TransactionType
    amount: PositiveFloat
    created_at: AwareDatetime  # Garante fuso horário armazenado

    class Config:
        from_attributes = True
        use_enum_values = True
