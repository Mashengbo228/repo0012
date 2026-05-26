from datetime import datetime
from src.services.duplicate_detection_service import DuplicateDetectionService
from src.services.health_score_service import HealthScoreService
from unittest.mock import MagicMock


def test_duplicate_detection_detects_duplicates():
    db = MagicMock()
    service = DuplicateDetectionService(db)

    class FakeEvent:
        def __init__(self, order_id, event_time):
            self.order_id = order_id
            self.event_time = event_time

    fake_events = [
        FakeEvent("ORD001", datetime(2024, 6, 15, 10, 0, 0)),
        FakeEvent("ORD001", datetime(2024, 6, 15, 11, 0, 0)),
        FakeEvent("ORD002", datetime(2024, 6, 15, 10, 0, 0)),
    ]
    service.event_repo = MagicMock()
    service.event_repo.list_by_campaign.return_value = fake_events

    result = service.detect_duplicates(1)
    assert len(result) == 1
    assert result[0]["order_id"] == "ORD001"
    assert result[0]["duplicate_count"] == 2


def test_health_score_no_events():
    db = MagicMock()
    service = HealthScoreService(db)
    service.event_repo = MagicMock()
    service.event_repo.count_by_campaign.return_value = 0

    result = service.calculate_health_score(1)
    assert result["health_score"] == 100.0
    assert result["total_events"] == 0


def test_health_score_with_deductions():
    db = MagicMock()
    service = HealthScoreService(db)
    service.event_repo = MagicMock()
    service.event_repo.count_by_campaign.return_value = 10
    service.landing_repo = MagicMock()
    service.landing_repo.count_missing_critical.return_value = 2
    service.case_repo = MagicMock()
    service.case_repo.count_by_status.return_value = 1
    service.asset_repo = MagicMock()
    service.asset_repo.count_by_campaign.return_value = 0

    result = service.calculate_health_score(1)
    assert result["health_score"] < 100.0
    assert len(result["deductions"]) == 3
