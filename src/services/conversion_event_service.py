from sqlalchemy.orm import Session
from src.repositories.conversion_event_repo import ConversionEventRepository
from src.repositories.attribution_window_repo import AttributionWindowRepository
from src.models.conversion_event import ConversionEvent
from src.schemas.conversion_event import ConversionEventCreate, ConversionEventImport
from typing import List
from datetime import datetime


class ConversionEventService:
    def __init__(self, db: Session):
        self.repo = ConversionEventRepository(db)
        self.window_repo = AttributionWindowRepository(db)

    def list_events(self, campaign_id: int, skip: int = 0, limit: int = 100) -> List[ConversionEvent]:
        return self.repo.list_by_campaign(campaign_id, skip=skip, limit=limit)

    def import_events(self, data: ConversionEventImport) -> List[ConversionEvent]:
        events = []
        for evt_data in data.events:
            evt = ConversionEvent(**evt_data.model_dump())
            if not self._is_within_window(evt):
                evt.is_attributed = False
            events.append(evt)
        return self.repo.create_many(events)

    def _is_within_window(self, evt: ConversionEvent) -> bool:
        diff = (evt.event_time - evt.click_time).total_seconds() / 3600
        return diff <= evt.attribution_window_hours

    def find_out_of_window_events(self, campaign_id: int, window_hours: int) -> List[ConversionEvent]:
        return self.repo.find_out_of_window(campaign_id, window_hours)
