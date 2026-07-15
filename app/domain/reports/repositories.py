from abc import ABC, abstractmethod


class ReportRepository(ABC):
    @abstractmethod
    async def fetch_report(self, filters):
        ...
