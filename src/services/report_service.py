from sqlalchemy.orm import Session
from src.repositories.attribution_report_repo import AttributionReportRepository
from src.repositories.conversion_event_repo import ConversionEventRepository
from src.repositories.creative_asset_repo import CreativeAssetRepository
from src.repositories.duplicate_case_repo import DuplicateCaseRepository
from src.models.attribution_report import AttributionReport
from src.services.health_score_service import HealthScoreService
from typing import Optional, Dict
from datetime import datetime


class ReportService:
    def __init__(self, db: Session):
        self.report_repo = AttributionReportRepository(db)
        self.event_repo = ConversionEventRepository(db)
        self.asset_repo = CreativeAssetRepository(db)
        self.case_repo = DuplicateCaseRepository(db)
        self.health_service = HealthScoreService(db)

    def get_campaign_report(self, campaign_id: int) -> Optional[AttributionReport]:
        return self.report_repo.get_latest_by_campaign(campaign_id)

    def generate_report(self, campaign_id: int) -> AttributionReport:
        total = self.event_repo.count_by_campaign(campaign_id)
        out_of_window = len(self.event_repo.find_out_of_window(campaign_id, 24))
        duplicate = self.case_repo.count_by_status(campaign_id, "open")
        missing_asset = 1 if self.asset_repo.count_by_campaign(campaign_id) == 0 else 0
        attributed = total - out_of_window - duplicate

        health = self.health_service.calculate_health_score(campaign_id)

        report = AttributionReport(
            campaign_id=campaign_id,
            report_date=datetime.utcnow(),
            total_events=total,
            attributed_events=max(0, attributed),
            out_of_window_events=out_of_window,
            duplicate_events=duplicate,
            missing_asset_events=missing_asset,
            health_score=health["health_score"],
            revenue=0,
            summary=f"Campaign {campaign_id} report generated at {datetime.utcnow().isoformat()}",
        )
        return self.report_repo.create(report)

    def get_report_summary(self, campaign_id: int) -> Dict:
        report = self.report_repo.get_latest_by_campaign(campaign_id)
        if not report:
            report = self.generate_report(campaign_id)
        return {
            "campaign_id": campaign_id,
            "report_date": report.report_date.isoformat() if report.report_date else None,
            "total_events": report.total_events,
            "attributed_events": report.attributed_events,
            "out_of_window_events": report.out_of_window_events,
            "duplicate_events": report.duplicate_events,
            "missing_asset_events": report.missing_asset_events,
            "health_score": float(report.health_score) if report.health_score else 100,
            "summary": report.summary,
        }
