
from fastapi import FastAPI
from app.presentation.api.v1.router import api_router
from app.shared.logging.logger import configure_logging
from app.shared.exceptions.handlers import authentication_exception_handler
from app.domain.authentication.exceptions import AuthenticationError
from app.shared.config.settings import get_settings
from app.infrastructure.databases import session as db_session

configure_logging()
app = FastAPI(title="Hotel Management SaaS")
app.add_exception_handler(AuthenticationError, authentication_exception_handler)
app.include_router(api_router)


@app.on_event("startup")
async def on_startup():
	settings = get_settings()
	# initialize DB engine and session factory
	db_session.init_db(settings)
	# attach to app state for dependencies
	app.state.SessionLocal = db_session.SessionLocal
	app.state.engine = db_session.engine


@app.on_event("shutdown")
async def on_shutdown():
	await db_session.close_db()
