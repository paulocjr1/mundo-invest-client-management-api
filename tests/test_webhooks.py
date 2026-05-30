"""
Testes do endpoint POST /webhooks/pipefy/card-updated.
 
Cobre:
  1. Processamento correto com prioridade_alta (patrimônio >= 200k).
  2. Processamento correto com prioridade_normal (patrimônio < 200k).
  3. Bloqueio de event_id duplicado (idempotência).
  4. 404 quando o cliente não existe no banco.
"""
import pytest
from fastapi.testclient import TestClient
 
CLIENTE_ALTO = {
    "cliente_nome": "Maria Alta",
    "cliente_email": "maria.alta@example.com",
    "tipo_solicitacao": "Abertura de conta",
    "valor_patrimonio": 200000,  # limiar exato → prioridade_alta
}
 
CLIENTE_NORMAL = {
    "cliente_nome": "Carlos Normal",
    "cliente_email": "carlos.normal@example.com",
    "tipo_solicitacao": "Consulta",
    "valor_patrimonio": 199999,  # abaixo do limiar → prioridade_normal
}
 
 
def _criar_cliente(client: TestClient, payload: dict) -> dict:
    """Helper para criar cliente via API."""
    resp = client.post("/clientes", json=payload)
    assert resp.status_code == 201
    return resp.json()
 
 
def test_webhook_prioridade_alta(client: TestClient):
    """Patrimônio >= 200k deve resultar em prioridade_alta e status Processado."""
    _criar_cliente(client, CLIENTE_ALTO)
 
    webhook_payload = {
        "event_id": "evt_alta_001",
        "card_id": "card_001",
        "cliente_email": CLIENTE_ALTO["cliente_email"],
        "timestamp": "2026-05-18T12:00:00Z",
    }
    response = client.post("/webhooks/pipefy/card-updated", json=webhook_payload)
 
    assert response.status_code == 200
    dados = response.json()
    assert dados["prioridade"] == "prioridade_alta"
    assert dados["status"] == "Processado"
    assert dados["event_id"] == "evt_alta_001"
 
 
def test_webhook_prioridade_normal(client: TestClient):
    """Patrimônio < 200k deve resultar em prioridade_normal e status Processado."""
    _criar_cliente(client, CLIENTE_NORMAL)
 
    webhook_payload = {
        "event_id": "evt_normal_001",
        "card_id": "card_002",
        "cliente_email": CLIENTE_NORMAL["cliente_email"],
        "timestamp": "2026-05-18T13:00:00Z",
    }
    response = client.post("/webhooks/pipefy/card-updated", json=webhook_payload)
 
    assert response.status_code == 200
    dados = response.json()
    assert dados["prioridade"] == "prioridade_normal"
    assert dados["status"] == "Processado"
 
 
def test_webhook_event_id_duplicado(client: TestClient):
    """Deve retornar 409 ao processar o mesmo event_id duas vezes (idempotência)."""
    _criar_cliente(client, CLIENTE_ALTO)
 
    webhook_payload = {
        "event_id": "evt_duplicado_001",
        "card_id": "card_003",
        "cliente_email": CLIENTE_ALTO["cliente_email"],
        "timestamp": "2026-05-18T14:00:00Z",
    }
 
    first = client.post("/webhooks/pipefy/card-updated", json=webhook_payload)
    assert first.status_code == 200
 
    # Segunda tentativa com o mesmo event_id deve ser bloqueada
    second = client.post("/webhooks/pipefy/card-updated", json=webhook_payload)
    assert second.status_code == 409
    assert "já foi processado" in second.json()["detail"].lower()
 
 
def test_webhook_cliente_nao_encontrado(client: TestClient):
    """Deve retornar 404 quando o e-mail do webhook não existe no banco."""
    webhook_payload = {
        "event_id": "evt_inexistente_001",
        "card_id": "card_404",
        "cliente_email": "nao.existe@example.com",
        "timestamp": "2026-05-18T15:00:00Z",
    }
    response = client.post("/webhooks/pipefy/card-updated", json=webhook_payload)
    assert response.status_code == 404
 