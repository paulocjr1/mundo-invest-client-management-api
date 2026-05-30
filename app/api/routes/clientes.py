from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
 
from app.core.database import get_db
from app.schemas.cliente import ClienteCreate, ClienteResponse
from app.services.cliente_service import ClienteService
 
router = APIRouter(prefix="/clientes", tags=["Clientes"])
 
 
@router.post(
    "",
    response_model=ClienteResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cria um novo cliente e mapeia para o Pipefy",
)
def criar_cliente(
    payload: ClienteCreate,
    db: Session = Depends(get_db),
) -> ClienteResponse:
    service = ClienteService(db)
    return service.criar_cliente(payload)