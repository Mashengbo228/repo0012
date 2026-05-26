#!/usr/bin/env python3
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.db.session import SessionLocal
from src.db.init_db import init_tables
from src.seed.seed_data import seed_all


def main() -> None:
    print("Creating tables...")
    init_tables()
    db = SessionLocal()
    try:
        print("Seeding data...")
        seed_all(db)
        print("Done.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
