from app.domain.users.repositories import UserRepository


class UserRepositoryImpl(UserRepository):
    async def get_by_id(self, user_id: str):
        raise NotImplementedError
