from sqlalchemy.orm import Session
from src.repositories.conversion_event_repo import ConversionEventRepository
from src.repositories.duplicate_case_repo import DuplicateCaseRepository
from src.models.duplicate_case import DuplicateCase
from typing import List, Dict
from collections import defaultdict
from datetime import datetime, timezone


class DuplicateDetectionService:
    def __init__(self, db: Session):
        self.event_repo = ConversionEventRepository(db)
        self.case_repo = DuplicateCaseRepository(db)

    def detect_duplicates(self, campaign_id: int) -> List[Dict]:
        events = self.event_repo.list_by_campaign(campaign_id)
        order_map: Dict[str, List] = defaultdict(list)
        for evt in events:
            order_map[evt.order_id].append(evt)

        duplicates = []
        for order_id, evts in order_map.items():
            if len(evts) > 1:
                duplicates.append({
                    "campaign_id": campaign_id,
                    "order_id": order_id,
                    "duplicate_count": len(evts),
                    "first_event_time": min(e.event_time for e in evts).isoformat(),
                    "last_event_time": max(e.event_time for e in evts).isoformat(),
                    "status": "open",
                    "detected_at": datetime.now(timezone.utc).isoformat(),
                })
        return duplicates

    def get_duplicate_summary(self, campaign_id: int) -> Dict:
        cases = self.case_repo.list_by_campaign(campaign_id)
        return {
            "campaign_id": campaign_id,
            "total_cases": len(cases),
            "open_cases": sum(1 for c in cases if c.status == "open"),
            "resolved_cases": sum(1 for c in cases if c.status == "resolved"),
        }
