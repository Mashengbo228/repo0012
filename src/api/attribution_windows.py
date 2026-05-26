from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from src.db.session import get_db
from src.schemas.attribution_window import AttributionWindowCreate, AttributionWindowUpdate, AttributionWindowResponse
from src.services.attribution_window_service import AttributionWindowService

router = APIRouter(prefix="/attribution-windows", tags=["归因窗口"])


@router.get("", response_model=List[AttributionWindowResponse])
def list_windows(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = AttributionWindowService(db)
    return service.list_windows(skip=skip, limit=limit)


@router.post("", response_model=AttributionWindowResponse, status_code=201)
def create_window(data: AttributionWindowCreate, db: Session = Depends(get_db)):
    service = AttributionWindowService(db)
    return service.create_window(data)


@router.get("/{window_id}", response_model=AttributionWindowResponse)
def get_window(window_id: int, db: Session = Depends(get_db)):
    service = AttributionWindowService(db)
    window = service.get_window(window_id)
    if not window:
        raise HTTPException(status_code=404, detail="Attribution window not found")
    return window


@router.put("/{window_id}", response_model=AttributionWindowResponse)
def update_window(window_id: int, data: AttributionWindowUpdate, db: Session = Depends(get_db)):
    service = AttributionWindowService(db)
    window = service.update_window(window_id, data)
    if not window:
        raise HTTPException(status_code=404, detail="Attribution window not found")
    return window


@router.delete("/{window_id}", status_code=204)
def delete_window(window_id: int, db: Session = Depends(get_db)):
    service = AttributionWindowService(db)
    if not service.delete_window(window_id):
        raise HTTPException(status_code=404, detail="Attribution window not found")
    return None
