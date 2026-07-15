
from app.infrastructure.authentication.password_hasher import BcryptPasswordHasher


def test_password_hasher_hash_and_verify():
    hasher = BcryptPasswordHasher()
    raw = "secret-password"
    hashed = hasher.hash_password(raw)
    assert hasher.verify_password(raw, hashed)
    assert not hasher.verify_password("bad-password", hashed)
