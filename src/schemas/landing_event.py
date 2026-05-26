from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class LandingEventBase(BaseModel):
    campaign_id: int
    event_name: str
    event_time: datetime
    session_id: str
    step_order: int = 0
    is_critical: bool = False
    is_missing: bool = False
    device_type: Optional[str] = None
    referrer: Optional[str] = None
    extra: Optional[str] = None


class LandingEventCreate(LandingEventBase):
    pass


class LandingEventUpdate(BaseModel):
    campaign_id: Optional[int] = None
    event_name: Optional[str] = None
    event_time: Optional[datetime] = None
    session_id: Optional[str] = None
    step_order: Optional[int] = None
    is_critical: Optional[bool] = None
    is_missing: Optional[bool] = None
    device_type: Optional[str] = None
    referrer: Optional[str] = None
    extra: Optional[str] = None


class LandingEventResponse(LandingEventBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: datetime
