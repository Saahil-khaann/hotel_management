
class AuthenticationError(Exception):
    pass


class InvalidCredentials(AuthenticationError):
    pass


class UserAlreadyExists(AuthenticationError):
    pass


class UserNotFound(AuthenticationError):
    pass


class InvalidToken(AuthenticationError):
    pass


class ExpiredToken(AuthenticationError):
    pass


class Unauthorized(AuthenticationError):
    pass
