
from datetime import timedelta
from app.infrastructure.authentication.jwt_service import JWTTokenService
from app.shared.config.settings import Settings


def test_jwt_service_creates_and_decodes_tokens():
    settings = Settings(
        secret_key="test-secret",
        database_host="db",
        database_port=5432,
        database_user="user",
        database_password="pass",
        database_name="test",
        pgadmin_email="admin@example.com",
        pgadmin_password="admin",
        access_token_expire_minutes=5,
        refresh_token_expire_days=7,
        jwt_algorithm="HS256",
    )
    service = JWTTokenService(settings)
    access_token = service.create_access_token("user-1", ["admin"])
    payload = service.decode_access_token(access_token)
    assert payload["sub"] == "user-1"
    assert payload["roles"] == ["admin"]
