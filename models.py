from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base

class BanRecord(Base):
    __tablename__ = "ban_records"

    id = Column(Integer, primary_key=True, index=True)
    server_name = Column(String, nullable=False)
    player_identifier_hash = Column(String, nullable=False, index=True)
    reason = Column(String, nullable=False)
    evidence_url = Column(String, nullable=True)
    reported_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="pending")