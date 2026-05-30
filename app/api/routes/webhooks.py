from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
 
from app.core.database import get_db
from app.schemas.webhook import WebhookCardUpdated, WebhookResponse
from app.services.webhook_service import WebhookService
 
router = APIRouter(prefix="/webhooks/pipefy", tags=["Webhooks"])
 
 
@router.post(
    "/card-updated",
    response_model=WebhookResponse,
    status_code=status.HTTP_200_OK,
    summary="Recebe notificação de atualização de card do Pipefy",
)
def card_updated(
    payload: WebhookCardUpdated,
    db: Session = Depends(get_db),
) -> WebhookResponse:
    service = WebhookService(db)
    return service.processar_card_updated(payload)
 