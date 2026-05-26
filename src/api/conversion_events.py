from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.session import get_db
from src.schemas.conversion_event import ConversionEventImport, ConversionEventResponse
from src.services.conversion_event_service import ConversionEventService

router = APIRouter(prefix="/conversion-events", tags=["转化事件"])


@router.get("", response_model=List[ConversionEventResponse])
def list_events(
    campaign_id: int = Query(..., ge=1),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = ConversionEventService(db)
    return service.list_events(campaign_id, skip=skip, limit=limit)


@router.post("/import", response_model=List[ConversionEventResponse], status_code=201)
def import_events(data: ConversionEventImport, db: Session = Depends(get_db)):
    service = ConversionEventService(db)
    return service.import_events(data)
