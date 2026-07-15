from abc import ABC, abstractmethod


class InvoiceRepository(ABC):
    @abstractmethod
    async def generate_invoice(self, invoice_data):
        ...
