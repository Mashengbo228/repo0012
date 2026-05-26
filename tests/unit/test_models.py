from datetime import datetime
from src.models.campaign import Campaign
from src.models.creative_asset import CreativeAsset
from src.models.conversion_event import ConversionEvent
from src.models.attribution_window import AttributionWindow
from src.models.landing_event import LandingEvent
from src.models.duplicate_case import DuplicateCase
from src.models.anomaly_rule import AnomalyRule
from src.models.attribution_report import AttributionReport


def test_campaign_creation():
    c = Campaign(
        name="Test Campaign",
        platform="douyin",
        budget=1000,
        status="active",
        start_date=datetime(2024, 1, 1),
        advertiser_id="adv_test",
    )
    assert c.name == "Test Campaign"
    assert c.platform == "douyin"
    assert c.status == "active"


def test_conversion_event_out_of_window():
    evt = ConversionEvent(
        campaign_id=1,
        order_id="ORD001",
        event_type="purchase",
        event_time=datetime(2024, 6, 15, 12, 0, 0),
        click_time=datetime(2024, 6, 15, 10, 0, 0),
        attribution_window_hours=1,
        is_attributed=True,
    )
    diff = (evt.event_time - evt.click_time).total_seconds() / 3600
    assert diff > evt.attribution_window_hours


def test_duplicate_case_counts():
    dc = DuplicateCase(
        campaign_id=1,
        order_id="ORD001",
        duplicate_count=3,
        first_event_time=datetime(2024, 6, 15, 10, 0, 0),
        last_event_time=datetime(2024, 6, 15, 14, 0, 0),
        status="open",
    )
    assert dc.duplicate_count == 3
    assert dc.status == "open"


def test_anomaly_rule_threshold():
    rule = AnomalyRule(
        rule_name="Test Rule",
        rule_type="delay",
        severity="high",
        threshold_value=24.0,
        threshold_unit="hours",
        is_active=True,
    )
    assert rule.threshold_value == 24.0
    assert rule.is_active is True


def test_attribution_report_defaults():
    r = AttributionReport(
        campaign_id=1,
        report_date=datetime(2024, 6, 15),
        total_events=0,
        health_score=100,
        revenue=0,
    )
    assert r.total_events == 0
    assert r.health_score == 100
    assert r.revenue == 0
