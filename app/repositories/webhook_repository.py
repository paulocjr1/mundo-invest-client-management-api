from sqlalchemy.orm import Session
from typing import Optional
from app.models.webhook_event import WebhookEvent


class WebhookRepository:
    def __init__(self, db: Session):
        self.db = db

    def buscar_por_event_id(self, event_id: str) -> Optional[WebhookEvent]:
        return (
            self.db.query(WebhookEvent)
            .filter(WebhookEvent.event_id == event_id)
            .first()
        )

    def registrar(
        self,
        event_id: str,
        card_id: str,
        cliente_email: str,
        timestamp: str,
    ) -> WebhookEvent:
        evento = WebhookEvent(
            event_id=event_id,
            card_id=card_id,
            cliente_email=cliente_email,
            timestamp=timestamp,
        )
        self.db.add(evento)
        self.db.commit()
        self.db.refresh(evento)
        return evento