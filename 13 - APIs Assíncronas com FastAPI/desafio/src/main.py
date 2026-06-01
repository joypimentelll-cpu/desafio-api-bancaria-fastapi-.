from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.controllers import account, auth, transaction
from src.exceptions import AccountNotFoundError, BusinessError

# Inicializa o FastAPI sem o ciclo de vida antigo que quebrava o app
app = FastAPI(title="API Bancária Assíncrona")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registra as rotas (Controllers)
app.include_router(account.router)
app.include_router(auth.router)
app.include_router(transaction.router)

# Tratamento global de erros customizados da API Bancária
@app.exception_handler(AccountNotFoundError)
async def account_not_found_exception_handler(request: Request, exc: AccountNotFoundError):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"message": "Account not found"},
    )

@app.exception_handler(BusinessError)
async def business_exception_handler(request: Request, exc: BusinessError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"message": str(exc)},
    )
