from typing import Optional


def validate_order_id(order_id: str) -> bool:
    return bool(order_id and len(order_id) <= 100)


def validate_campaign_status(status: str) -> bool:
    return status in {"active", "paused", "archived"}


def validate_platform(platform: str) -> bool:
    return platform in {"douyin", "toutiao", "oceanengine", "wechat", "baidu", "kuaishou"}


def validate_severity(severity: str) -> bool:
    return severity in {"low", "medium", "high", "critical"}
