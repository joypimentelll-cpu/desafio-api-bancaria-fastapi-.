from pydantic import BaseModel, PositiveFloat, AwareDatetime

class AccountIn(BaseModel):
    user_id: int
    balance: PositiveFloat

# MELHORIA: Schema de saída estruturado para a conta bancária
class AccountOut(BaseModel):
    id: int
    user_id: int
    balance: float
    created_at: AwareDatetime  # Fuso horário explícito na criação da conta

    class Config:
        from_attributes = True
