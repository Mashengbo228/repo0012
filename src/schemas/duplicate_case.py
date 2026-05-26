from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class DuplicateCaseBase(BaseModel):
    campaign_id: int
    order_id: str
    duplicate_count: int = 2
    first_event_time: datetime
    last_event_time: datetime
    status: str = "open"
    resolution: Optional[str] = None
    detected_at: datetime


class DuplicateCaseCreate(DuplicateCaseBase):
    pass


class DuplicateCaseUpdate(BaseModel):
    campaign_id: Optional[int] = None
    order_id: Optional[str] = None
    duplicate_count: Optional[int] = None
    first_event_time: Optional[datetime] = None
    last_event_time: Optional[datetime] = None
    status: Optional[str] = None
    resolution: Optional[str] = None
    detected_at: Optional[datetime] = None


class DuplicateCaseResponse(DuplicateCaseBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: datetime
