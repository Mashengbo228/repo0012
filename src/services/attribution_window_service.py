from sqlalchemy.orm import Session
from src.repositories.attribution_window_repo import AttributionWindowRepository
from src.models.attribution_window import AttributionWindow
from src.schemas.attribution_window import AttributionWindowCreate, AttributionWindowUpdate
from typing import List, Optional


class AttributionWindowService:
    def __init__(self, db: Session):
        self.repo = AttributionWindowRepository(db)

    def get_window(self, window_id: int) -> Optional[AttributionWindow]:
        return self.repo.get_by_id(window_id)

    def list_windows(self, skip: int = 0, limit: int = 100) -> List[AttributionWindow]:
        return self.repo.list_all(skip=skip, limit=limit)

    def get_active_window(self, platform: str, event_type: str) -> Optional[AttributionWindow]:
        return self.repo.get_active_by_platform(platform, event_type)

    def create_window(self, data: AttributionWindowCreate) -> AttributionWindow:
        window = AttributionWindow(**data.model_dump())
        return self.repo.create(window)

    def update_window(self, window_id: int, data: AttributionWindowUpdate) -> Optional[AttributionWindow]:
        window = self.repo.get_by_id(window_id)
        if not window:
            return None
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(window, key, value)
        return self.repo.update(window)

    def delete_window(self, window_id: int) -> bool:
        window = self.repo.get_by_id(window_id)
        if not window:
            return False
        self.repo.delete(window)
        return True
