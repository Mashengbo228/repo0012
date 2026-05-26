from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.session import get_db
from src.schemas.attribution_report import AttributionReportResponse
from src.services.report_service import ReportService

router = APIRouter(prefix="/reports", tags=["报告"])


@router.get("/campaign/{campaign_id}")
def get_campaign_report(campaign_id: int, db: Session = Depends(get_db)):
    service = ReportService(db)
    report = service.get_report_summary(campaign_id)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return report


@router.post("/campaign/{campaign_id}/generate", response_model=AttributionReportResponse, status_code=201)
def generate_campaign_report(campaign_id: int, db: Session = Depends(get_db)):
    service = ReportService(db)
    return service.generate_report(campaign_id)
