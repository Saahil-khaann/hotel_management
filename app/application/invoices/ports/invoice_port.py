from abc import ABC, abstractmethod


class InvoicePort(ABC):
    @abstractmethod
    async def generate_invoice(self, invoice_data):
        ...
