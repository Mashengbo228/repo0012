from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class ConversionEventBase(BaseModel):
    campaign_id: int
    order_id: str
    event_type: str
    event_time: datetime
    click_time: datetime
    value: float = 0
    currency: str = "CNY"
    attribution_window_hours: int = 24
    is_attributed: bool = True
    device_id: Optional[str] = None
    ip_address: Optional[str] = None
    extra_data: Optional[str] = None


class ConversionEventCreate(ConversionEventBase):
    pass


class ConversionEventImport(BaseModel):
    events: list[ConversionEventCreate]


class ConversionEventUpdate(BaseModel):
    campaign_id: Optional[int] = None
    order_id: Optional[str] = None
    event_type: Optional[str] = None
    event_time: Optional[datetime] = None
    click_time: Optional[datetime] = None
    value: Optional[float] = None
    currency: Optional[str] = None
    attribution_window_hours: Optional[int] = None
    is_attributed: Optional[bool] = None
    device_id: Optional[str] = None
    ip_address: Optional[str] = None
    extra_data: Optional[str] = None


class ConversionEventResponse(ConversionEventBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: datetime
