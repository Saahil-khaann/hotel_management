from app.domain.invoices.repositories import InvoiceRepository


class InvoiceRepositoryImpl(InvoiceRepository):
    async def generate_invoice(self, invoice_data):
        raise NotImplementedError
