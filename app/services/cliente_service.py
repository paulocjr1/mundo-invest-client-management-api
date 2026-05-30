from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.repositories.cliente_repository import ClienteRepository
from app.services.pipefy_service import PipefyService
from app.schemas.cliente import ClienteCreate, ClienteResponse
from app.models.cliente import Cliente


class ClienteService:
    def __init__(self, db: Session):
        self.repo = ClienteRepository(db)
        self.pipefy = PipefyService()

    def criar_cliente(self, dados: ClienteCreate) -> ClienteResponse:
        existente = self.repo.buscar_por_email(dados.cliente_email)
        if existente:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Já existe um cliente com o e-mail '{dados.cliente_email}'.",
            )

        cliente: Cliente = self.repo.criar(
            nome=dados.cliente_nome,
            email=dados.cliente_email,
            tipo_solicitacao=dados.tipo_solicitacao,
            valor_patrimonio=dados.valor_patrimonio,
        )

        card_id = self.pipefy.criar_card(
            nome=dados.cliente_nome,
            email=dados.cliente_email,
            valor_patrimonio=dados.valor_patrimonio,
            tipo_solicitacao=dados.tipo_solicitacao,
        )

        if card_id:
            cliente = self.repo.salvar_pipefy_card_id(cliente, card_id)

        return ClienteResponse.model_validate(cliente)