from sqlalchemy import text
from src.db.base import Base
from src.db.session import engine, SessionLocal
from src.db.init_db import init_tables


def test_engine_connects():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        assert result.scalar() == 1


def test_session_lifecycle():
    db = SessionLocal()
    try:
        result = db.execute(text("SELECT 1"))
        assert result.scalar() == 1
    finally:
        db.close()


def test_init_tables_creates_tables():
    init_tables()
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT table_name FROM information_schema.tables WHERE table_schema='public'")
        )
        tables = {row[0] for row in result}
        expected = {
            "campaigns",
            "creative_assets",
            "conversion_events",
            "attribution_windows",
            "landing_events",
            "duplicate_cases",
            "anomaly_rules",
            "attribution_reports",
        }
        assert expected.issubset(tables)
