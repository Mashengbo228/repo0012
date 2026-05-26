from sqlalchemy import String, Integer, ForeignKey, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from src.db.base import Base, TimestampMixin


class DuplicateCase(Base, TimestampMixin):
    __tablename__ = "duplicate_cases"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    campaign_id: Mapped[int] = mapped_column(
        ForeignKey("campaigns.id"), nullable=False
    )
    order_id: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    duplicate_count: Mapped[int] = mapped_column(Integer, default=2)
    first_event_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    last_event_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="open")
    resolution: Mapped[str] = mapped_column(Text, nullable=True)
    detected_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    campaign: Mapped["Campaign"] = relationship("Campaign", backref="duplicate_cases")
