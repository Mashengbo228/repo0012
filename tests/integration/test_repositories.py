import pytest
from sqlalchemy.orm import Session
from src.db.session import SessionLocal
from src.db.init_db import init_tables
from src.repositories.campaign_repo import CampaignRepository
from src.models.campaign import Campaign
from datetime import datetime


@pytest.fixture(scope="module")
def db():
    init_tables()
    session = SessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.close()


def test_campaign_repo_create_and_get(db: Session):
    repo = CampaignRepository(db)
    campaign = Campaign(
        name="Repo Test",
        platform="douyin",
        budget=1000,
        status="active",
        start_date=datetime(2024, 1, 1),
        advertiser_id="adv_repo",
    )
    created = repo.create(campaign)
    assert created.id is not None
    fetched = repo.get_by_id(created.id)
    assert fetched is not None
    assert fetched.name == "Repo Test"


def test_campaign_repo_list(db: Session):
    repo = CampaignRepository(db)
    campaigns = repo.list_all(limit=10)
    assert isinstance(campaigns, list)


def test_campaign_repo_count(db: Session):
    repo = CampaignRepository(db)
    count = repo.count()
    assert count >= 0
