from sqlalchemy import BigInteger, Column, Integer, String

from backend.db.database import Base


class Player(Base):
    __tablename__ = "players"

    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(BigInteger, unique=True, index=True, nullable=False)
    username = Column(String(255), nullable=True)
    display_name = Column(String(255), nullable=True)
