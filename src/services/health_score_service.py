from sqlalchemy.orm import Session
from src.repositories.conversion_event_repo import ConversionEventRepository
from src.repositories.landing_event_repo import LandingEventRepository
from src.repositories.creative_asset_repo import CreativeAssetRepository
from src.repositories.duplicate_case_repo import DuplicateCaseRepository
from typing import Dict


class HealthScoreService:
    def __init__(self, db: Session):
        self.event_repo = ConversionEventRepository(db)
        self.landing_repo = LandingEventRepository(db)
        self.asset_repo = CreativeAssetRepository(db)
        self.case_repo = DuplicateCaseRepository(db)

    def calculate_health_score(self, campaign_id: int) -> Dict:
        total = self.event_repo.count_by_campaign(campaign_id)
        if total == 0:
            return {
                "campaign_id": campaign_id,
                "health_score": 100.0,
                "total_events": 0,
                "deductions": [],
            }

        deductions = []
        score = 100.0

        missing_critical = self.landing_repo.count_missing_critical(campaign_id)
        if missing_critical > 0:
            deduction = min(missing_critical * 5, 30)
            score -= deduction
            deductions.append({
                "type": "missing_critical_landing_event",
                "count": missing_critical,
                "deduction": deduction,
                "reason": "落地页关键事件断点会降低归因健康分",
            })

        duplicate_cases = self.case_repo.count_by_status(campaign_id, "open")
        if duplicate_cases > 0:
            deduction = min(duplicate_cases * 3, 20)
            score -= deduction
            deductions.append({
                "type": "duplicate_attribution",
                "count": duplicate_cases,
                "deduction": deduction,
                "reason": "重复订单号只能归因一次",
            })

        has_assets = self.asset_repo.count_by_campaign(campaign_id) > 0
        if not has_assets:
            score -= 15
            deductions.append({
                "type": "missing_creative_asset",
                "count": 1,
                "deduction": 15,
                "reason": "素材缺失时报告维度不完整",
            })

        score = max(0.0, score)
        return {
            "campaign_id": campaign_id,
            "health_score": round(score, 2),
            "total_events": total,
            "deductions": deductions,
        }
