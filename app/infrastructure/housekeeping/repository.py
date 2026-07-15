from app.domain.housekeeping.repositories import HousekeepingRepository


class HousekeepingRepositoryImpl(HousekeepingRepository):
    async def schedule_task(self, task_data):
        raise NotImplementedError
