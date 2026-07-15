from app.domain.payments.providers import PaymentProvider


class PaymentProviderBase(PaymentProvider):
    async def charge(self, amount: float, currency: str, metadata: dict) -> dict:
        raise NotImplementedError
