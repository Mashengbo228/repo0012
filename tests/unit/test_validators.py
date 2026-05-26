from src.utils.validators import (
    validate_order_id,
    validate_campaign_status,
    validate_platform,
    validate_severity,
)


def test_validate_order_id():
    assert validate_order_id("ORD123") is True
    assert validate_order_id("") is False
    assert validate_order_id("x" * 101) is False


def test_validate_campaign_status():
    assert validate_campaign_status("active") is True
    assert validate_campaign_status("paused") is True
    assert validate_campaign_status("unknown") is False


def test_validate_platform():
    assert validate_platform("douyin") is True
    assert validate_platform("wechat") is True
    assert validate_platform("unknown") is False


def test_validate_severity():
    assert validate_severity("low") is True
    assert validate_severity("critical") is True
    assert validate_severity("unknown") is False
