from sqlalchemy.orm import Session
from src.repositories.creative_asset_repo import CreativeAssetRepository
from src.models.creative_asset import CreativeAsset
from src.schemas.creative_asset import CreativeAssetCreate, CreativeAssetUpdate
from typing import List, Optional


class CreativeAssetService:
    def __init__(self, db: Session):
        self.repo = CreativeAssetRepository(db)

    def get_asset(self, asset_id: int) -> Optional[CreativeAsset]:
        return self.repo.get_by_id(asset_id)

    def list_assets(self, campaign_id: Optional[int] = None, skip: int = 0, limit: int = 100) -> List[CreativeAsset]:
        if campaign_id is not None:
            return self.repo.list_by_campaign(campaign_id, skip=skip, limit=limit)
        return self.repo.list_all(skip=skip, limit=limit)

    def create_asset(self, data: CreativeAssetCreate) -> CreativeAsset:
        asset = CreativeAsset(**data.model_dump())
        return self.repo.create(asset)

    def update_asset(self, asset_id: int, data: CreativeAssetUpdate) -> Optional[CreativeAsset]:
        asset = self.repo.get_by_id(asset_id)
        if not asset:
            return None
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(asset, key, value)
        return self.repo.update(asset)

    def delete_asset(self, asset_id: int) -> bool:
        asset = self.repo.get_by_id(asset_id)
        if not asset:
            return False
        self.repo.delete(asset)
        return True

    def has_assets_for_campaign(self, campaign_id: int) -> bool:
        return self.repo.count_by_campaign(campaign_id) > 0
