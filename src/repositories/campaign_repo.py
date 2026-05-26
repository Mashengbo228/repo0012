from sqlalchemy.orm import Session
from src.models.campaign import Campaign
from typing import List, Optional


class CampaignRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, campaign_id: int) -> Optional[Campaign]:
        return self.db.query(Campaign).filter(Campaign.id == campaign_id).first()

    def list_all(self, skip: int = 0, limit: int = 100) -> List[Campaign]:
        return self.db.query(Campaign).offset(skip).limit(limit).all()

    def create(self, campaign: Campaign) -> Campaign:
        self.db.add(campaign)
        self.db.commit()
        self.db.refresh(campaign)
        return campaign

    def update(self, campaign: Campaign) -> Campaign:
        self.db.commit()
        self.db.refresh(campaign)
        return campaign

    def delete(self, campaign: Campaign) -> None:
        self.db.delete(campaign)
        self.db.commit()

    def count(self) -> int:
        return self.db.query(Campaign).count()
