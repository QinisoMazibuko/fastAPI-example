from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker 
from sqlalchemy.orm import declarative_base
from interview_pro.domain.config import get_settings

settings = get_settings()

_engine = None
_async_session_local = None
Base = declarative_base()

def get_engine():
    global _engine
    if _engine is None:
        _engine = create_async_engine(settings.database_url)
    return _engine

def get_sessionmaker():
    global _async_session_local
    if _async_session_local is None:
        _async_session_local = async_sessionmaker(
            get_engine(), class_=AsyncSession, expire_on_commit=False
        )
    return _async_session_local

async def get_async_session() -> AsyncSession:
    async with get_sessionmaker()() as session:
        yield session
