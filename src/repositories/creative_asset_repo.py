from sqlalchemy.orm import Session
from src.models.creative_asset import CreativeAsset
from typing import List, Optional


class CreativeAssetRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, asset_id: int) -> Optional[CreativeAsset]:
        return self.db.query(CreativeAsset).filter(CreativeAsset.id == asset_id).first()

    def list_by_campaign(self, campaign_id: int, skip: int = 0, limit: int = 100) -> List[CreativeAsset]:
        return (
            self.db.query(CreativeAsset)
            .filter(CreativeAsset.campaign_id == campaign_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def list_all(self, skip: int = 0, limit: int = 100) -> List[CreativeAsset]:
        return self.db.query(CreativeAsset).offset(skip).limit(limit).all()

    def create(self, asset: CreativeAsset) -> CreativeAsset:
        self.db.add(asset)
        self.db.commit()
        self.db.refresh(asset)
        return asset

    def update(self, asset: CreativeAsset) -> CreativeAsset:
        self.db.commit()
        self.db.refresh(asset)
        return asset

    def delete(self, asset: CreativeAsset) -> None:
        self.db.delete(asset)
        self.db.commit()

    def count_by_campaign(self, campaign_id: int) -> int:
        return self.db.query(CreativeAsset).filter(CreativeAsset.campaign_id == campaign_id).count()
