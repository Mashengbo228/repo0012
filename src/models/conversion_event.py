from sqlalchemy import String, Numeric, DateTime, Integer, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from src.db.base import Base, TimestampMixin


class ConversionEvent(Base, TimestampMixin):
    __tablename__ = "conversion_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    campaign_id: Mapped[int] = mapped_column(
        ForeignKey("campaigns.id"), nullable=False
    )
    order_id: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    event_type: Mapped[str] = mapped_column(String(50), nullable=False)
    event_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    click_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    value: Mapped[float] = mapped_column(Numeric(14, 2), default=0)
    currency: Mapped[str] = mapped_column(String(10), default="CNY")
    attribution_window_hours: Mapped[int] = mapped_column(Integer, default=24)
    is_attributed: Mapped[bool] = mapped_column(default=True)
    device_id: Mapped[str] = mapped_column(String(100), nullable=True)
    ip_address: Mapped[str] = mapped_column(String(50), nullable=True)
    extra_data: Mapped[str] = mapped_column(Text, nullable=True)

    campaign: Mapped["Campaign"] = relationship("Campaign", backref="conversion_events")
