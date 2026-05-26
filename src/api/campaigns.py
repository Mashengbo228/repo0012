from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.session import get_db
from src.schemas.campaign import CampaignCreate, CampaignUpdate, CampaignResponse
from src.services.campaign_service import CampaignService

router = APIRouter(prefix="/campaigns", tags=["广告计划"])


@router.get("", response_model=List[CampaignResponse])
def list_campaigns(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = CampaignService(db)
    return service.list_campaigns(skip=skip, limit=limit)


@router.post("", response_model=CampaignResponse, status_code=201)
def create_campaign(data: CampaignCreate, db: Session = Depends(get_db)):
    service = CampaignService(db)
    return service.create_campaign(data)


@router.get("/{campaign_id}", response_model=CampaignResponse)
def get_campaign(campaign_id: int, db: Session = Depends(get_db)):
    service = CampaignService(db)
    campaign = service.get_campaign(campaign_id)
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return campaign


@router.put("/{campaign_id}", response_model=CampaignResponse)
def update_campaign(campaign_id: int, data: CampaignUpdate, db: Session = Depends(get_db)):
    service = CampaignService(db)
    campaign = service.update_campaign(campaign_id, data)
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return campaign


@router.delete("/{campaign_id}", status_code=204)
def delete_campaign(campaign_id: int, db: Session = Depends(get_db)):
    service = CampaignService(db)
    if not service.delete_campaign(campaign_id):
        raise HTTPException(status_code=404, detail="Campaign not found")
    return None
