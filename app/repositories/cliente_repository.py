from sqlalchemy.orm import Session
from typing import Optional
from app.models.cliente import Cliente


class ClienteRepository:
    def __init__(self, db: Session):
        self.db = db

    def criar(
        self,
        nome: str,
        email: str,
        tipo_solicitacao: str,
        valor_patrimonio: int,
        status: str = "Aguardando Análise",
    ) -> Cliente:
        cliente = Cliente(
            nome=nome,
            email=email,
            tipo_solicitacao=tipo_solicitacao,
            valor_patrimonio=valor_patrimonio,
            status=status,
        )
        self.db.add(cliente)
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def buscar_por_email(self, email: str) -> Optional[Cliente]:
        return self.db.query(Cliente).filter(Cliente.email == email).first()

    def buscar_por_id(self, cliente_id: int) -> Optional[Cliente]:
        return self.db.query(Cliente).filter(Cliente.id == cliente_id).first()

    def atualizar_status_e_prioridade(
        self,
        cliente: Cliente,
        status: str,
        prioridade: str,
    ) -> Cliente:
        cliente.status = status
        cliente.prioridade = prioridade
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def salvar_pipefy_card_id(self, cliente: Cliente, card_id: str) -> Cliente:
        cliente.pipefy_card_id = card_id
        self.db.commit()
        self.db.refresh(cliente)
        return cliente