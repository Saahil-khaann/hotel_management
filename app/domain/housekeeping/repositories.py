from abc import ABC, abstractmethod


class HousekeepingRepository(ABC):
    @abstractmethod
    async def schedule_task(self, task_data):
        ...
