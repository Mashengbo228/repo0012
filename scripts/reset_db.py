#!/usr/bin/env python3
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.db.base import Base
from src.db.session import engine, SessionLocal
from src.seed.seed_data import seed_all


def main() -> None:
    print("Dropping all tables...")
    Base.metadata.drop_all(bind=engine)
    print("Creating tables...")
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        print("Seeding data...")
        seed_all(db)
        print("Done.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
