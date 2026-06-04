"""Load celebrities.json into the database (run manually)."""

import json
from pathlib import Path

from backend.db.database import SessionLocal, init_db
from backend.models.player import Player

ROOT = Path(__file__).resolve().parents[2]
CELEBRITIES_PATH = ROOT / "data" / "celebrities.json"


def seed():
    init_db()
    celebrities = json.loads(CELEBRITIES_PATH.read_text(encoding="utf-8"))
    print(f"Loaded {len(celebrities)} celebrities from {CELEBRITIES_PATH}")
    db = SessionLocal()
    try:
        # Phase 1: ensure tables exist; celebrity rows stored in JSON file for now
        count = db.query(Player).count()
        print(f"Players in DB: {count}")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
