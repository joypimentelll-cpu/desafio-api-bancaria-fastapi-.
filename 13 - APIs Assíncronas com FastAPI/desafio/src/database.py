from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
import sqlalchemy as sa
from src.config import settings

# Criamos o engine assíncrono usando a URL configurada
engine = create_async_engine(
    settings.database_url,
    echo=True
)
# Configuração da sessão assíncrona
async_session = async_sessionmaker(
    engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)

metadata = sa.MetaData()

# Função (dependência) para obter a sessão nas rotas da API
async def get_db_session() -> AsyncSession:
    async with async_session() as session:
        yield session
