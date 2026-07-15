from abc import ABC, abstractmethod


class PaymentRepository(ABC):
    @abstractmethod
    async def process_payment(self, payment_data):
        ...
