from app.domain.notifications.providers import NotificationProvider


class NotificationProviderBase(NotificationProvider):
    async def notify(self, recipient: str, payload: dict) -> bool:
        raise NotImplementedError
