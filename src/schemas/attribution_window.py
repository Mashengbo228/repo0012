from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class AttributionWindowBase(BaseModel):
    platform: str
    event_type: str
    window_hours: int
    window_days: int = 1
    effective_from: datetime
    effective_to: Optional[datetime] = None
    description: Optional[str] = None
    is_active: bool = True


class AttributionWindowCreate(AttributionWindowBase):
    pass


class AttributionWindowUpdate(BaseModel):
    platform: Optional[str] = None
    event_type: Optional[str] = None
    window_hours: Optional[int] = None
    window_days: Optional[int] = None
    effective_from: Optional[datetime] = None
    effective_to: Optional[datetime] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class AttributionWindowResponse(AttributionWindowBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: datetime
