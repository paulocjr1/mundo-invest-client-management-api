from fastapi import FastAPI
from contextlib import asynccontextmanager
 
from app.core.database import create_tables
from app.api.routes.clientes import router as clientes_router
from app.api.routes.webhooks import router as webhooks_router
 
 
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Cria as tabelas ao subir a aplicação (idempotente)
    create_tables()
    yield
 
 
app = FastAPI(
    title="Mundo Invest — Client Management API",
    description="Gerenciamento de clientes e integração com Pipefy via GraphQL.",
    version="1.0.0",
    lifespan=lifespan,
)
 
app.include_router(clientes_router)
app.include_router(webhooks_router)
 
 
@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
 