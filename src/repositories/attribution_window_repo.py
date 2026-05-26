from sqlalchemy.orm import Session
from src.models.attribution_window import AttributionWindow
from typing import List, Optional


class AttributionWindowRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, window_id: int) -> Optional[AttributionWindow]:
        return self.db.query(AttributionWindow).filter(AttributionWindow.id == window_id).first()

    def list_all(self, skip: int = 0, limit: int = 100) -> List[AttributionWindow]:
        return self.db.query(AttributionWindow).offset(skip).limit(limit).all()

    def get_active_by_platform(self, platform: str, event_type: str) -> Optional[AttributionWindow]:
        return (
            self.db.query(AttributionWindow)
            .filter(
                AttributionWindow.platform == platform,
                AttributionWindow.event_type == event_type,
                AttributionWindow.is_active == True,
            )
            .first()
        )

    def create(self, window: AttributionWindow) -> AttributionWindow:
        self.db.add(window)
        self.db.commit()
        self.db.refresh(window)
        return window

    def update(self, window: AttributionWindow) -> AttributionWindow:
        self.db.commit()
        self.db.refresh(window)
        return window

    def delete(self, window: AttributionWindow) -> None:
        self.db.delete(window)
        self.db.commit()
