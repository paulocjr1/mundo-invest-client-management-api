from pydantic import BaseModel, EmailStr, field_validator
from datetime import datetime
 
 
class WebhookCardUpdated(BaseModel):
    event_id: str
    card_id: str
    cliente_email: EmailStr
    timestamp: str
 
    @field_validator("event_id", "card_id")
    @classmethod
    def nao_vazio(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Campo não pode ser vazio")
        return v.strip()
 
 
class WebhookResponse(BaseModel):
    message: str
    event_id: str
    cliente_email: str
    prioridade: str
    status: str