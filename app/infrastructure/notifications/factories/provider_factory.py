from typing import Type
from app.infrastructure.notifications.providers.base import NotificationProviderBase


class NotificationProviderFactory:
    def get_provider(self, provider_name: str) -> Type[NotificationProviderBase]:
        raise NotImplementedError
