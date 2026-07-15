from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from typing import ClassVar
import re


EMAIL_PATTERN: ClassVar[re.Pattern] = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PHONE_PATTERN: ClassVar[re.Pattern] = re.compile(r"^[0-9\-\+\s\(\)]+$")


@dataclass(frozen=True)
class EmailAddress:
    value: str

    def __post_init__(self) -> None:
        if not self.value or not EMAIL_PATTERN.match(self.value):
            raise ValueError(f"Invalid email address: {self.value}")


@dataclass(frozen=True)
class PhoneNumber:
    value: str

    def __post_init__(self) -> None:
        if not self.value or not PHONE_PATTERN.match(self.value):
            raise ValueError(f"Invalid phone number: {self.value}")


@dataclass(frozen=True)
class Address:
    country: str
    state: str
    city: str
    zip_code: str
    address: str

    def __post_init__(self) -> None:
        if not all([self.country, self.state, self.city, self.zip_code, self.address]):
            raise ValueError("All address fields must be provided")


@dataclass(frozen=True)
class Money:
    amount: Decimal
    currency: str = "USD"

    def __post_init__(self) -> None:
        try:
            value = Decimal(self.amount)
        except (InvalidOperation, TypeError):
            raise ValueError(f"Invalid monetary amount: {self.amount}")
        if value < 0:
            raise ValueError("Money amount cannot be negative")
        object.__setattr__(self, "amount", value)
        if not self.currency:
            raise ValueError("Currency must be provided")


@dataclass(frozen=True)
class RoomNumber:
    value: str

    def __post_init__(self) -> None:
        if not self.value or not self.value.strip():
            raise ValueError("Room number cannot be empty")
