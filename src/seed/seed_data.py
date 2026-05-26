from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from src.models.campaign import Campaign
from src.models.creative_asset import CreativeAsset
from src.models.conversion_event import ConversionEvent
from src.models.attribution_window import AttributionWindow
from src.models.landing_event import LandingEvent
from src.models.duplicate_case import DuplicateCase
from src.models.anomaly_rule import AnomalyRule
from src.models.attribution_report import AttributionReport


def seed_all(db: Session) -> None:
    seed_campaigns(db)
    seed_creative_assets(db)
    seed_conversion_events(db)
    seed_attribution_windows(db)
    seed_landing_events(db)
    seed_duplicate_cases(db)
    seed_anomaly_rules(db)
    seed_attribution_reports(db)


def seed_campaigns(db: Session) -> None:
    campaigns = [
        Campaign(name="夏季大促-抖音", platform="douyin", budget=50000, status="active", start_date=datetime(2024, 6, 1), advertiser_id="adv_001", target_url="https://example.com/summer", description="夏季促销活动主计划"),
        Campaign(name="品牌曝光-头条", platform="toutiao", budget=30000, status="active", start_date=datetime(2024, 5, 15), advertiser_id="adv_002", target_url="https://example.com/brand", description="品牌曝光计划"),
        Campaign(name="拉新专项-快手", platform="kuaishou", budget=20000, status="paused", start_date=datetime(2024, 4, 20), end_date=datetime(2024, 5, 20), advertiser_id="adv_003", target_url="https://example.com/newuser", description="新用户拉新"),
        Campaign(name="双11预热-百度", platform="baidu", budget=80000, status="active", start_date=datetime(2024, 10, 1), advertiser_id="adv_004", target_url="https://example.com/11pre", description="双11预热投放"),
        Campaign(name="春节活动-微信", platform="wechat", budget=60000, status="active", start_date=datetime(2024, 1, 10), end_date=datetime(2024, 2, 20), advertiser_id="adv_005", target_url="https://example.com/spring", description="春节营销活动"),
        Campaign(name="日常投放-巨量", platform="oceanengine", budget=15000, status="archived", start_date=datetime(2024, 3, 1), end_date=datetime(2024, 3, 31), advertiser_id="adv_006", target_url="https://example.com/daily", description="日常投放计划"),
    ]
    db.add_all(campaigns)
    db.commit()


def seed_creative_assets(db: Session) -> None:
    assets = [
        CreativeAsset(campaign_id=1, asset_type="video", name="夏季大促主视频", url="https://cdn.example.com/v1.mp4", dimension="1080x1920", file_size=15240, status="active"),
        CreativeAsset(campaign_id=1, asset_type="image", name="夏季大促banner", url="https://cdn.example.com/b1.jpg", dimension="750x300", file_size=320, status="active"),
        CreativeAsset(campaign_id=2, asset_type="video", name="品牌故事视频", url="https://cdn.example.com/v2.mp4", dimension="1080x1920", file_size=21000, status="active"),
        CreativeAsset(campaign_id=2, asset_type="image", name="品牌logo", url="https://cdn.example.com/logo.png", dimension="200x200", file_size=45, status="active"),
        CreativeAsset(campaign_id=3, asset_type="video", name="拉新引导视频", url="https://cdn.example.com/v3.mp4", dimension="720x1280", file_size=9800, status="paused"),
        CreativeAsset(campaign_id=4, asset_type="image", name="双11主图", url="https://cdn.example.com/11.jpg", dimension="800x800", file_size=520, status="active"),
        CreativeAsset(campaign_id=5, asset_type="video", name="春节祝福视频", url="https://cdn.example.com/spring.mp4", dimension="1080x1920", file_size=18000, status="active"),
        CreativeAsset(campaign_id=6, asset_type="image", name="日常素材", url="https://cdn.example.com/daily.jpg", dimension="750x300", file_size=280, status="archived"),
    ]
    db.add_all(assets)
    db.commit()


def seed_conversion_events(db: Session) -> None:
    base = datetime(2024, 6, 15, 10, 0, 0)
    events = [
        ConversionEvent(campaign_id=1, order_id="ORD20240615001", event_type="purchase", event_time=base + timedelta(hours=2), click_time=base, value=199.0, currency="CNY", attribution_window_hours=24, is_attributed=True, device_id="dev_a1", ip_address="192.168.1.1"),
        ConversionEvent(campaign_id=1, order_id="ORD20240615002", event_type="purchase", event_time=base + timedelta(hours=5), click_time=base, value=299.0, currency="CNY", attribution_window_hours=24, is_attributed=True, device_id="dev_a2", ip_address="192.168.1.2"),
        ConversionEvent(campaign_id=1, order_id="ORD20240615003", event_type="purchase", event_time=base + timedelta(hours=26), click_time=base, value=159.0, currency="CNY", attribution_window_hours=24, is_attributed=False, device_id="dev_a3", ip_address="192.168.1.3"),
        ConversionEvent(campaign_id=1, order_id="ORD20240615001", event_type="purchase", event_time=base + timedelta(hours=8), click_time=base, value=199.0, currency="CNY", attribution_window_hours=24, is_attributed=True, device_id="dev_a1", ip_address="192.168.1.1"),
        ConversionEvent(campaign_id=2, order_id="ORD20240615004", event_type="register", event_time=base + timedelta(hours=1), click_time=base, value=0, currency="CNY", attribution_window_hours=48, is_attributed=True, device_id="dev_b1", ip_address="192.168.2.1"),
        ConversionEvent(campaign_id=2, order_id="ORD20240615005", event_type="register", event_time=base + timedelta(hours=3), click_time=base, value=0, currency="CNY", attribution_window_hours=48, is_attributed=True, device_id="dev_b2", ip_address="192.168.2.2"),
        ConversionEvent(campaign_id=2, order_id="ORD20240615006", event_type="purchase", event_time=base + timedelta(hours=50), click_time=base, value=499.0, currency="CNY", attribution_window_hours=48, is_attributed=False, device_id="dev_b3", ip_address="192.168.2.3"),
        ConversionEvent(campaign_id=3, order_id="ORD20240615007", event_type="purchase", event_time=base + timedelta(hours=4), click_time=base, value=99.0, currency="CNY", attribution_window_hours=12, is_attributed=True, device_id="dev_c1", ip_address="192.168.3.1"),
        ConversionEvent(campaign_id=4, order_id="ORD20240615008", event_type="purchase", event_time=base + timedelta(hours=6), click_time=base, value=899.0, currency="CNY", attribution_window_hours=72, is_attributed=True, device_id="dev_d1", ip_address="192.168.4.1"),
        ConversionEvent(campaign_id=5, order_id="ORD20240615009", event_type="register", event_time=base + timedelta(hours=2), click_time=base, value=0, currency="CNY", attribution_window_hours=24, is_attributed=True, device_id="dev_e1", ip_address="192.168.5.1"),
    ]
    db.add_all(events)
    db.commit()


def seed_attribution_windows(db: Session) -> None:
    windows = [
        AttributionWindow(platform="douyin", event_type="purchase", window_hours=24, window_days=1, effective_from=datetime(2024, 1, 1), description="抖音购买归因窗口", is_active=True),
        AttributionWindow(platform="toutiao", event_type="register", window_hours=48, window_days=2, effective_from=datetime(2024, 1, 1), description="头条注册归因窗口", is_active=True),
        AttributionWindow(platform="kuaishou", event_type="purchase", window_hours=12, window_days=1, effective_from=datetime(2024, 3, 1), description="快手购买归因窗口", is_active=True),
        AttributionWindow(platform="baidu", event_type="purchase", window_hours=72, window_days=3, effective_from=datetime(2024, 1, 1), description="百度购买归因窗口", is_active=True),
    ]
    db.add_all(windows)
    db.commit()


def seed_landing_events(db: Session) -> None:
    base = datetime(2024, 6, 15, 10, 0, 0)
    events = [
        LandingEvent(campaign_id=1, event_name="page_view", event_time=base, session_id="sess_001", step_order=1, is_critical=False, is_missing=False, device_type="mobile", referrer="https://douyin.com"),
        LandingEvent(campaign_id=1, event_name="click_product", event_time=base + timedelta(minutes=2), session_id="sess_001", step_order=2, is_critical=True, is_missing=False, device_type="mobile", referrer="https://douyin.com"),
        LandingEvent(campaign_id=1, event_name="add_cart", event_time=base + timedelta(minutes=5), session_id="sess_001", step_order=3, is_critical=True, is_missing=True, device_type="mobile", referrer="https://douyin.com"),
        LandingEvent(campaign_id=1, event_name="checkout", event_time=base + timedelta(minutes=8), session_id="sess_001", step_order=4, is_critical=True, is_missing=False, device_type="mobile", referrer="https://douyin.com"),
        LandingEvent(campaign_id=2, event_name="page_view", event_time=base, session_id="sess_002", step_order=1, is_critical=False, is_missing=False, device_type="mobile", referrer="https://toutiao.com"),
        LandingEvent(campaign_id=2, event_name="click_register", event_time=base + timedelta(minutes=1), session_id="sess_002", step_order=2, is_critical=True, is_missing=False, device_type="mobile", referrer="https://toutiao.com"),
        LandingEvent(campaign_id=2, event_name="submit_form", event_time=base + timedelta(minutes=3), session_id="sess_002", step_order=3, is_critical=True, is_missing=False, device_type="mobile", referrer="https://toutiao.com"),
        LandingEvent(campaign_id=3, event_name="page_view", event_time=base, session_id="sess_003", step_order=1, is_critical=False, is_missing=False, device_type="pc", referrer="https://kuaishou.com"),
        LandingEvent(campaign_id=3, event_name="click_product", event_time=base + timedelta(minutes=2), session_id="sess_003", step_order=2, is_critical=True, is_missing=True, device_type="pc", referrer="https://kuaishou.com"),
    ]
    db.add_all(events)
    db.commit()


def seed_duplicate_cases(db: Session) -> None:
    base = datetime(2024, 6, 15, 10, 0, 0)
    cases = [
        DuplicateCase(campaign_id=1, order_id="ORD20240615001", duplicate_count=2, first_event_time=base, last_event_time=base + timedelta(hours=8), status="open", detected_at=base + timedelta(hours=8)),
        DuplicateCase(campaign_id=2, order_id="ORD20240615004", duplicate_count=1, first_event_time=base, last_event_time=base + timedelta(hours=1), status="resolved", resolution="已确认唯一", detected_at=base + timedelta(hours=1)),
        DuplicateCase(campaign_id=3, order_id="ORD20240615007", duplicate_count=1, first_event_time=base, last_event_time=base + timedelta(hours=4), status="open", detected_at=base + timedelta(hours=4)),
        DuplicateCase(campaign_id=4, order_id="ORD20240615008", duplicate_count=1, first_event_time=base, last_event_time=base + timedelta(hours=6), status="open", detected_at=base + timedelta(hours=6)),
    ]
    db.add_all(cases)
    db.commit()


def seed_anomaly_rules(db: Session) -> None:
    rules = [
        AnomalyRule(rule_name="转化延迟超过24小时", rule_type="delay", severity="high", threshold_value=24.0, threshold_unit="hours", description="转化事件点击到转化时间超过24小时", is_active=True, check_expression="event_time - click_time > 24h"),
        AnomalyRule(rule_name="重复订单归因", rule_type="duplicate", severity="critical", threshold_value=1.0, threshold_unit="count", description="同一订单号被多次归因", is_active=True, check_expression="count(order_id) > 1"),
        AnomalyRule(rule_name="素材维度缺失", rule_type="missing_asset", severity="medium", threshold_value=0.0, threshold_unit="count", description="转化事件关联不到素材", is_active=True, check_expression="creative_asset_count == 0"),
        AnomalyRule(rule_name="落地页关键事件断点", rule_type="breakpoint", severity="high", threshold_value=0.0, threshold_unit="count", description="落地页关键步骤事件缺失", is_active=True, check_expression="missing_critical_event > 0"),
        AnomalyRule(rule_name="归因窗口外转化", rule_type="out_of_window", severity="medium", threshold_value=0.0, threshold_unit="count", description="转化事件超出归因窗口", is_active=True, check_expression="event_time - click_time > window_hours"),
        AnomalyRule(rule_name="健康分低于60", rule_type="health_score", severity="high", threshold_value=60.0, threshold_unit="score", description="归因健康分低于阈值", is_active=True, check_expression="health_score < 60"),
    ]
    db.add_all(rules)
    db.commit()


def seed_attribution_reports(db: Session) -> None:
    reports = [
        AttributionReport(campaign_id=1, report_date=datetime(2024, 6, 15, 23, 59, 59), total_events=4, attributed_events=3, out_of_window_events=1, duplicate_events=1, missing_asset_events=0, health_score=75.0, revenue=657.0, summary="抖音夏季大促归因报告"),
        AttributionReport(campaign_id=2, report_date=datetime(2024, 6, 15, 23, 59, 59), total_events=3, attributed_events=2, out_of_window_events=1, duplicate_events=0, missing_asset_events=0, health_score=85.0, revenue=499.0, summary="头条品牌曝光归因报告"),
        AttributionReport(campaign_id=3, report_date=datetime(2024, 6, 15, 23, 59, 59), total_events=1, attributed_events=1, out_of_window_events=0, duplicate_events=0, missing_asset_events=0, health_score=90.0, revenue=99.0, summary="快手拉新专项归因报告"),
        AttributionReport(campaign_id=4, report_date=datetime(2024, 6, 15, 23, 59, 59), total_events=1, attributed_events=1, out_of_window_events=0, duplicate_events=0, missing_asset_events=0, health_score=95.0, revenue=899.0, summary="百度双11预热归因报告"),
    ]
    db.add_all(reports)
    db.commit()
