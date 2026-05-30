from sqlalchemy import Column, Integer, String, BigInteger, DateTime
from sqlalchemy.sql import func
from app.core.database import Base
 
 
class Cliente(Base):
    __tablename__ = "clientes"
 
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    tipo_solicitacao = Column(String(255), nullable=False)
    valor_patrimonio = Column(BigInteger, nullable=False)
    status = Column(String(50), nullable=False, default="Aguardando Análise")
    prioridade = Column(String(50), nullable=True)
    pipefy_card_id = Column(String(100), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
 
    def __repr__(self) -> str:
        return f"<Cliente(id={self.id}, email={self.email}, status={self.status})>"
 