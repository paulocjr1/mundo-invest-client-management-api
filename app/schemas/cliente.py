from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional
from datetime import datetime
 
 
class ClienteCreate(BaseModel):
    cliente_nome: str
    cliente_email: EmailStr
    tipo_solicitacao: str
    valor_patrimonio: int
 
    @field_validator("cliente_nome")
    @classmethod
    def nome_nao_vazio(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("cliente_nome não pode ser vazio")
        return v.strip()
 
    @field_validator("tipo_solicitacao")
    @classmethod
    def tipo_nao_vazio(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("tipo_solicitacao não pode ser vazio")
        return v.strip()
 
    @field_validator("valor_patrimonio")
    @classmethod
    def patrimonio_positivo(cls, v: int) -> int:
        if v < 0:
            raise ValueError("valor_patrimonio deve ser maior ou igual a zero")
        return v
 
 
class ClienteResponse(BaseModel):
    id: int
    nome: str
    email: str
    tipo_solicitacao: str
    valor_patrimonio: int
    status: str
    prioridade: Optional[str]
    pipefy_card_id: Optional[str]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
 
    model_config = {"from_attributes": True}