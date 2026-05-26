from sqlalchemy.orm import Session
from src.models.attribution_report import AttributionReport
from typing import List, Optional
from datetime import datetime


class AttributionReportRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, report_id: int) -> Optional[AttributionReport]:
        return self.db.query(AttributionReport).filter(AttributionReport.id == report_id).first()

    def list_by_campaign(self, campaign_id: int, skip: int = 0, limit: int = 100) -> List[AttributionReport]:
        return (
            self.db.query(AttributionReport)
            .filter(AttributionReport.campaign_id == campaign_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def list_all(self, skip: int = 0, limit: int = 100) -> List[AttributionReport]:
        return self.db.query(AttributionReport).offset(skip).limit(limit).all()

    def get_latest_by_campaign(self, campaign_id: int) -> Optional[AttributionReport]:
        return (
            self.db.query(AttributionReport)
            .filter(AttributionReport.campaign_id == campaign_id)
            .order_by(AttributionReport.report_date.desc())
            .first()
        )

    def create(self, report: AttributionReport) -> AttributionReport:
        self.db.add(report)
        self.db.commit()
        self.db.refresh(report)
        return report

    def update(self, report: AttributionReport) -> AttributionReport:
        self.db.commit()
        self.db.refresh(report)
        return report

    def delete(self, report: AttributionReport) -> None:
        self.db.delete(report)
        self.db.commit()
