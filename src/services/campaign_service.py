from sqlalchemy.orm import Session
from src.repositories.campaign_repo import CampaignRepository
from src.models.campaign import Campaign
from src.schemas.campaign import CampaignCreate, CampaignUpdate
from typing import List, Optional


class CampaignService:
    def __init__(self, db: Session):
        self.repo = CampaignRepository(db)

    def get_campaign(self, campaign_id: int) -> Optional[Campaign]:
        return self.repo.get_by_id(campaign_id)

    def list_campaigns(self, skip: int = 0, limit: int = 100) -> List[Campaign]:
        return self.repo.list_all(skip=skip, limit=limit)

    def create_campaign(self, data: CampaignCreate) -> Campaign:
        campaign = Campaign(**data.model_dump())
        return self.repo.create(campaign)

    def update_campaign(self, campaign_id: int, data: CampaignUpdate) -> Optional[Campaign]:
        campaign = self.repo.get_by_id(campaign_id)
        if not campaign:
            return None
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(campaign, key, value)
        return self.repo.update(campaign)

    def delete_campaign(self, campaign_id: int) -> bool:
        campaign = self.repo.get_by_id(campaign_id)
        if not campaign:
            return False
        self.repo.delete(campaign)
        return True
