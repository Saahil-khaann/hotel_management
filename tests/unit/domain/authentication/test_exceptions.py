
import pytest
from app.domain.authentication.exceptions import InvalidCredentials, UserAlreadyExists, UserNotFound, InvalidToken


def test_custom_authentication_exceptions():
    with pytest.raises(InvalidCredentials):
        raise InvalidCredentials("Bad credentials")
    with pytest.raises(UserAlreadyExists):
        raise UserAlreadyExists("Duplicate user")
    with pytest.raises(UserNotFound):
        raise UserNotFound("Missing user")
    with pytest.raises(InvalidToken):
        raise InvalidToken("Bad token")
