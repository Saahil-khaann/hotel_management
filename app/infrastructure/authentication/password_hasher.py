
import asyncio
import bcrypt
from app.domain.authentication.services import PasswordHasher


class BcryptPasswordHasher(PasswordHasher):
    async def hash_password(self, plain_text: str) -> str:
        def _hash(p: str) -> bytes:
            return bcrypt.hashpw(p.encode("utf-8"), bcrypt.gensalt())

        hashed = await asyncio.to_thread(_hash, plain_text)
        return hashed.decode("utf-8")

    async def verify_password(self, plain_text: str, hashed: str) -> bool:
        def _verify(p: str, h: str) -> bool:
            return bcrypt.checkpw(p.encode("utf-8"), h.encode("utf-8"))

        return await asyncio.to_thread(_verify, plain_text, hashed)
