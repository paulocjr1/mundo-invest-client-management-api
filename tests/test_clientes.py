"""
Testes do endpoint POST /clientes.
 
Cobre:
  1. Criação com payload válido e persistência no banco.
  2. Rejeição de e-mail inválido.
  3. Rejeição de campos obrigatórios ausentes.
  4. Conflito ao cadastrar e-mail duplicado.
"""
import pytest
from fastapi.testclient import TestClient
 
PAYLOAD_VALIDO = {
    "cliente_nome": "João Silva",
    "cliente_email": "joao.silva@example.com",
    "tipo_solicitacao": "Atualização cadastral",
    "valor_patrimonio": 250000,
}
 
 
def test_criar_cliente_sucesso(client: TestClient):
    """Deve criar o cliente, retornar 201 e persistir com status Aguardando Análise."""
    response = client.post("/clientes", json=PAYLOAD_VALIDO)
 
    assert response.status_code == 201
    dados = response.json()
 
    assert dados["email"] == PAYLOAD_VALIDO["cliente_email"]
    assert dados["nome"] == PAYLOAD_VALIDO["cliente_nome"]
    assert dados["valor_patrimonio"] == PAYLOAD_VALIDO["valor_patrimonio"]
    assert dados["status"] == "Aguardando Análise"
    assert dados["id"] is not None
    # card_id simulado deve ter sido salvo
    assert dados["pipefy_card_id"] == "card_simulado_001"
 
 
def test_criar_cliente_email_invalido(client: TestClient):
    """Deve retornar 422 quando o e-mail não é válido."""
    payload = {**PAYLOAD_VALIDO, "cliente_email": "email-invalido"}
    response = client.post("/clientes", json=payload)
    assert response.status_code == 422
 
 
def test_criar_cliente_campo_obrigatorio_ausente(client: TestClient):
    """Deve retornar 422 quando um campo obrigatório está faltando."""
    payload = {k: v for k, v in PAYLOAD_VALIDO.items() if k != "cliente_nome"}
    response = client.post("/clientes", json=payload)
    assert response.status_code == 422
 
 
def test_criar_cliente_patrimonio_negativo(client: TestClient):
    """Deve retornar 422 quando o patrimônio é negativo."""
    payload = {**PAYLOAD_VALIDO, "valor_patrimonio": -1}
    response = client.post("/clientes", json=payload)
    assert response.status_code == 422
 
 
def test_criar_cliente_email_duplicado(client: TestClient):
    """Deve retornar 409 ao tentar cadastrar o mesmo e-mail duas vezes."""
    client.post("/clientes", json=PAYLOAD_VALIDO)
    response = client.post("/clientes", json=PAYLOAD_VALIDO)
    assert response.status_code == 409
    assert "e-mail" in response.json()["detail"].lower()
 