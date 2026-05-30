from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.repositories.cliente_repository import ClienteRepository
from app.repositories.webhook_repository import WebhookRepository
from app.services.pipefy_service import PipefyService
from app.schemas.webhook import WebhookCardUpdated, WebhookResponse
from app.utils.validators import calcular_prioridade
from app.core.config import settings


class WebhookService:
    def __init__(self, db: Session):
        self.cliente_repo = ClienteRepository(db)
        self.webhook_repo = WebhookRepository(db)
        self.pipefy = PipefyService()

    def processar_card_updated(self, payload: WebhookCardUpdated) -> WebhookResponse:
        # 1. Idempotência — rejeita event_id já processado
        evento_existente = self.webhook_repo.buscar_por_event_id(payload.event_id)
        if evento_existente:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Evento '{payload.event_id}' já foi processado anteriormente.",
            )

        # 2. Busca cliente pelo e-mail
        cliente = self.cliente_repo.buscar_por_email(payload.cliente_email)
        if not cliente:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Cliente com e-mail '{payload.cliente_email}' não encontrado.",
            )

        # 3. Regra de negócio: calcula prioridade com base no patrimônio
        prioridade = calcular_prioridade(
            cliente.valor_patrimonio,
            limiar=settings.PATRIMONIO_MINIMO_ALTA_PRIORIDADE,
        )
        novo_status = "Processado"

        # 4. Atualiza Pipefy com novo status e prioridade (simulado ou real)
        card_id = cliente.pipefy_card_id or payload.card_id
        self.pipefy.atualizar_card(
            card_id=card_id,
            novo_status=novo_status,
            prioridade=prioridade,
        )

        # 5. Atualiza banco local
        self.cliente_repo.atualizar_status_e_prioridade(
            cliente=cliente,
            status=novo_status,
            prioridade=prioridade,
        )

        # 6. Registra evento para garantir idempotência futura
        self.webhook_repo.registrar(
            event_id=payload.event_id,
            card_id=payload.card_id,
            cliente_email=payload.cliente_email,
            timestamp=payload.timestamp,
        )

        return WebhookResponse(
            message="Evento processado com sucesso.",
            event_id=payload.event_id,
            cliente_email=payload.cliente_email,
            prioridade=prioridade,
            status=novo_status,
        )