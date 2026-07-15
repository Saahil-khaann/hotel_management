from abc import ABC, abstractmethod


class HousekeepingPort(ABC):
    @abstractmethod
    async def schedule(self, task_data):
        ...
