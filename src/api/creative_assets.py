from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from src.db.session import get_db
from src.schemas.creative_asset import CreativeAssetCreate, CreativeAssetUpdate, CreativeAssetResponse
from src.services.creative_asset_service import CreativeAssetService

router = APIRouter(prefix="/creative-assets", tags=["素材"])


@router.get("", response_model=List[CreativeAssetResponse])
def list_assets(
    campaign_id: Optional[int] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = CreativeAssetService(db)
    return service.list_assets(campaign_id=campaign_id, skip=skip, limit=limit)


@router.post("", response_model=CreativeAssetResponse, status_code=201)
def create_asset(data: CreativeAssetCreate, db: Session = Depends(get_db)):
    service = CreativeAssetService(db)
    return service.create_asset(data)


@router.get("/{asset_id}", response_model=CreativeAssetResponse)
def get_asset(asset_id: int, db: Session = Depends(get_db)):
    service = CreativeAssetService(db)
    asset = service.get_asset(asset_id)
    if not asset:
        raise HTTPException(status_code=404, detail="Creative asset not found")
    return asset


@router.put("/{asset_id}", response_model=CreativeAssetResponse)
def update_asset(asset_id: int, data: CreativeAssetUpdate, db: Session = Depends(get_db)):
    service = CreativeAssetService(db)
    asset = service.update_asset(asset_id, data)
    if not asset:
        raise HTTPException(status_code=404, detail="Creative asset not found")
    return asset


@router.delete("/{asset_id}", status_code=204)
def delete_asset(asset_id: int, db: Session = Depends(get_db)):
    service = CreativeAssetService(db)
    if not service.delete_asset(asset_id):
        raise HTTPException(status_code=404, detail="Creative asset not found")
    return None
