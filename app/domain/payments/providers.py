from abc import ABC, abstractmethod


class PaymentProvider(ABC):
    @abstractmethod
    async def charge(self, amount: float, currency: str, metadata: dict) -> dict:
        ...
