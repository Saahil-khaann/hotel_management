from abc import ABC, abstractmethod


class ReportPort(ABC):
    @abstractmethod
    async def fetch(self, filters):
        ...
