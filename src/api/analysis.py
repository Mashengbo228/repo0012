from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from src.db.session import get_db
from src.services.duplicate_detection_service import DuplicateDetectionService
from src.services.health_score_service import HealthScoreService

router = APIRouter(prefix="/analysis", tags=["分析"])


@router.get("/duplicates")
def get_duplicates(
    campaign_id: int = Query(..., ge=1),
    db: Session = Depends(get_db),
):
    service = DuplicateDetectionService(db)
    return service.detect_duplicates(campaign_id)


@router.get("/attribution-health")
def get_attribution_health(
    campaign_id: int = Query(..., ge=1),
    db: Session = Depends(get_db),
):
    service = HealthScoreService(db)
    return service.calculate_health_score(campaign_id)
