from app.domain.reports.repositories import ReportRepository


class ReportRepositoryImpl(ReportRepository):
    async def fetch_report(self, filters):
        raise NotImplementedError
