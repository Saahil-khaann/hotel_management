from typing import Type
from app.infrastructure.payments.providers.base import PaymentProviderBase


class PaymentProviderFactory:
    def get_provider(self, provider_name: str) -> Type[PaymentProviderBase]:
        raise NotImplementedError
