from sqlalchemy.orm import Session
from src.models.duplicate_case import DuplicateCase
from typing import List, Optional


class DuplicateCaseRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, case_id: int) -> Optional[DuplicateCase]:
        return self.db.query(DuplicateCase).filter(DuplicateCase.id == case_id).first()

    def list_by_campaign(self, campaign_id: int, skip: int = 0, limit: int = 100) -> List[DuplicateCase]:
        return (
            self.db.query(DuplicateCase)
            .filter(DuplicateCase.campaign_id == campaign_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def list_all(self, skip: int = 0, limit: int = 100) -> List[DuplicateCase]:
        return self.db.query(DuplicateCase).offset(skip).limit(limit).all()

    def create(self, case: DuplicateCase) -> DuplicateCase:
        self.db.add(case)
        self.db.commit()
        self.db.refresh(case)
        return case

    def update(self, case: DuplicateCase) -> DuplicateCase:
        self.db.commit()
        self.db.refresh(case)
        return case

    def delete(self, case: DuplicateCase) -> None:
        self.db.delete(case)
        self.db.commit()

    def count_by_status(self, campaign_id: int, status: str) -> int:
        return (
            self.db.query(DuplicateCase)
            .filter(
                DuplicateCase.campaign_id == campaign_id,
                DuplicateCase.status == status,
            )
            .count()
        )
