from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.core.database import Base
 
 
class WebhookEvent(Base):
    __tablename__ = "webhook_events"
 
    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(String(100), unique=True, nullable=False, index=True)
    card_id = Column(String(100), nullable=False)
    cliente_email = Column(String(255), nullable=False)
    timestamp = Column(String(50), nullable=False)
    processed_at = Column(DateTime(timezone=True), server_default=func.now())
 
    def __repr__(self) -> str:
        return f"<WebhookEvent(event_id={self.event_id}, card_id={self.card_id})>"
 