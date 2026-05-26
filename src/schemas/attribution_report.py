from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class AttributionReportBase(BaseModel):
    campaign_id: int
    report_date: datetime
    total_events: int = 0
    attributed_events: int = 0
    out_of_window_events: int = 0
    duplicate_events: int = 0
    missing_asset_events: int = 0
    health_score: float = 100
    revenue: float = 0
    summary: Optional[str] = None


class AttributionReportCreate(AttributionReportBase):
    pass


class AttributionReportUpdate(BaseModel):
    campaign_id: Optional[int] = None
    report_date: Optional[datetime] = None
    total_events: Optional[int] = None
    attributed_events: Optional[int] = None
    out_of_window_events: Optional[int] = None
    duplicate_events: Optional[int] = None
    missing_asset_events: Optional[int] = None
    health_score: Optional[float] = None
    revenue: Optional[float] = None
    summary: Optional[str] = None


class AttributionReportResponse(AttributionReportBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: datetime
