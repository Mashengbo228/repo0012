from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class CampaignBase(BaseModel):
    name: str
    platform: str
    budget: float = 0
    status: str = "active"
    start_date: datetime
    end_date: Optional[datetime] = None
    advertiser_id: str
    target_url: Optional[str] = None
    description: Optional[str] = None


class CampaignCreate(CampaignBase):
    pass


class CampaignUpdate(BaseModel):
    name: Optional[str] = None
    platform: Optional[str] = None
    budget: Optional[float] = None
    status: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    advertiser_id: Optional[str] = None
    target_url: Optional[str] = None
    description: Optional[str] = None


class CampaignResponse(CampaignBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: datetime
