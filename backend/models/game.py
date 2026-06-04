import json
from sqlalchemy import Column, Integer, String, Text

from backend.db.database import Base


class GameSession(Base):
    __tablename__ = "game_sessions"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String(64), unique=True, index=True, nullable=False)
    game_type = Column(String(32), nullable=False)
    status = Column(String(32), default="pending")
    state_json = Column(Text, default="{}")

    def get_state(self) -> dict:
        try:
            return json.loads(self.state_json or "{}")
        except json.JSONDecodeError:
            return {}

    def set_state(self, data: dict) -> None:
        self.state_json = json.dumps(data)
