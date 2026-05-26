from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class CreativeAssetBase(BaseModel):
    campaign_id: int
    asset_type: str
    name: str
    url: Optional[str] = None
    dimension: Optional[str] = None
    file_size: int = 0
    status: str = "active"


class CreativeAssetCreate(CreativeAssetBase):
    pass


class CreativeAssetUpdate(BaseModel):
    campaign_id: Optional[int] = None
    asset_type: Optional[str] = None
    name: Optional[str] = None
    url: Optional[str] = None
    dimension: Optional[str] = None
    file_size: Optional[int] = None
    status: Optional[str] = None


class CreativeAssetResponse(CreativeAssetBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: datetime
