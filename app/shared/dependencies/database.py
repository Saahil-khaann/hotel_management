
from fastapi import Request
from app.infrastructure.databases import session as db_session


async def get_db(request: Request):
    # SessionLocal is injected into app.state during startup
    SessionLocal = getattr(request.app.state, "SessionLocal", None) or db_session.SessionLocal
    if SessionLocal is None:
        raise RuntimeError("Database not initialized. Ensure application startup has run init_db.")
    async with SessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
