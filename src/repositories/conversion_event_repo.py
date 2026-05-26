from sqlalchemy.orm import Session
from src.models.conversion_event import ConversionEvent
from typing import List, Optional
from datetime import datetime


class ConversionEventRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, event_id: int) -> Optional[ConversionEvent]:
        return self.db.query(ConversionEvent).filter(ConversionEvent.id == event_id).first()

    def list_by_campaign(self, campaign_id: int, skip: int = 0, limit: int = 100) -> List[ConversionEvent]:
        return (
            self.db.query(ConversionEvent)
            .filter(ConversionEvent.campaign_id == campaign_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def list_all(self, skip: int = 0, limit: int = 100) -> List[ConversionEvent]:
        return self.db.query(ConversionEvent).offset(skip).limit(limit).all()

    def create(self, event: ConversionEvent) -> ConversionEvent:
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)
        return event

    def create_many(self, events: List[ConversionEvent]) -> List[ConversionEvent]:
        self.db.add_all(events)
        self.db.commit()
        for e in events:
            self.db.refresh(e)
        return events

    def update(self, event: ConversionEvent) -> ConversionEvent:
        self.db.commit()
        self.db.refresh(event)
        return event

    def delete(self, event: ConversionEvent) -> None:
        self.db.delete(event)
        self.db.commit()

    def count_by_campaign(self, campaign_id: int) -> int:
        return self.db.query(ConversionEvent).filter(ConversionEvent.campaign_id == campaign_id).count()

    def find_by_order_id(self, order_id: str) -> List[ConversionEvent]:
        return self.db.query(ConversionEvent).filter(ConversionEvent.order_id == order_id).all()

    def find_out_of_window(self, campaign_id: int, window_hours: int) -> List[ConversionEvent]:
        from sqlalchemy import text
        sql = text("""
            SELECT * FROM conversion_events
            WHERE campaign_id = :cid
            AND EXTRACT(EPOCH FROM (event_time - click_time)) / 3600 > :wh
        """)
        return self.db.execute(sql, {"cid": campaign_id, "wh": window_hours}).mappings().all()
