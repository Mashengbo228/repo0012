from sqlalchemy.orm import Session
from src.models.landing_event import LandingEvent
from typing import List, Optional


class LandingEventRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, event_id: int) -> Optional[LandingEvent]:
        return self.db.query(LandingEvent).filter(LandingEvent.id == event_id).first()

    def list_by_campaign(self, campaign_id: int, skip: int = 0, limit: int = 100) -> List[LandingEvent]:
        return (
            self.db.query(LandingEvent)
            .filter(LandingEvent.campaign_id == campaign_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def list_all(self, skip: int = 0, limit: int = 100) -> List[LandingEvent]:
        return self.db.query(LandingEvent).offset(skip).limit(limit).all()

    def create(self, event: LandingEvent) -> LandingEvent:
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)
        return event

    def update(self, event: LandingEvent) -> LandingEvent:
        self.db.commit()
        self.db.refresh(event)
        return event

    def delete(self, event: LandingEvent) -> None:
        self.db.delete(event)
        self.db.commit()

    def count_missing_critical(self, campaign_id: int) -> int:
        return (
            self.db.query(LandingEvent)
            .filter(
                LandingEvent.campaign_id == campaign_id,
                LandingEvent.is_critical == True,
                LandingEvent.is_missing == True,
            )
            .count()
        )
