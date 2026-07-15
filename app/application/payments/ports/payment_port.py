from abc import ABC, abstractmethod


class PaymentPort(ABC):
    @abstractmethod
    async def process(self, payment_data):
        ...
