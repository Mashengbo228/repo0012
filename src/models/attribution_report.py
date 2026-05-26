from sqlalchemy import String, Integer, ForeignKey, DateTime, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from src.db.base import Base, TimestampMixin


class AttributionReport(Base, TimestampMixin):
    __tablename__ = "attribution_reports"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    campaign_id: Mapped[int] = mapped_column(
        ForeignKey("campaigns.id"), nullable=False
    )
    report_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    total_events: Mapped[int] = mapped_column(Integer, default=0)
    attributed_events: Mapped[int] = mapped_column(Integer, default=0)
    out_of_window_events: Mapped[int] = mapped_column(Integer, default=0)
    duplicate_events: Mapped[int] = mapped_column(Integer, default=0)
    missing_asset_events: Mapped[int] = mapped_column(Integer, default=0)
    health_score: Mapped[float] = mapped_column(Numeric(5, 2), default=100)
    revenue: Mapped[float] = mapped_column(Numeric(14, 2), default=0)
    summary: Mapped[str] = mapped_column(Text, nullable=True)

    campaign: Mapped["Campaign"] = relationship("Campaign", backref="attribution_reports")
