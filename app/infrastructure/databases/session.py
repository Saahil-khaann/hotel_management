from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, AsyncEngine
from sqlalchemy.orm import sessionmaker
from typing import Optional

# Engine and SessionLocal are initialized during application startup to avoid import-time side-effects
engine: Optional[AsyncEngine] = None
SessionLocal: Optional[sessionmaker] = None


def init_db(settings) -> None:
	global engine, SessionLocal
	engine = create_async_engine(settings.database_url, future=True)
	SessionLocal = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


async def close_db() -> None:
	global engine
	if engine is not None:
		await engine.dispose()
