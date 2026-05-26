from src.db.base import Base
from src.db.session import engine


def init_tables() -> None:
    Base.metadata.create_all(bind=engine)
