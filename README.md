# Mundo Invest — Client Management API

API desenvolvida em Python com FastAPI para gerenciamento de clientes e simulação de integração com o Pipefy utilizando GraphQL.

## Objetivo

A aplicação permite:

- Cadastro de clientes
- Persistência em banco de dados SQLite
- Simulação de criação de cards no Pipefy via GraphQL
- Processamento de webhooks do Pipefy
- Aplicação de regras de negócio para definição de prioridade
- Controle de idempotência para evitar processamento duplicado
- Testes automatizados

---

# Tecnologias Utilizadas

- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- HTTPX

---

## Estrutura do Projeto

```text
Teste-Tecnico/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │
│   ├── core/
│   │
│   ├── models/
│   │
│   ├── repositories/
│   │
│   ├── schemas/
│   │
│   ├── services/
│   │
│   └── main.py
│
├── tests/
│   ├── conftest.py
│   ├── test_clientes.py
│   └── test_webhooks.py
│
├── mundo_invest.db
├── requirements.txt
└── README.md
```

---

# Como Executar Localmente

## 1. Clonar o projeto

```bash
git clone <url-do-repositorio>
cd Teste-Tecnico
```

## 2. Criar ambiente virtual

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac:

```bash
python -m venv venv
source venv/bin/activate
```

---

## 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 4. Executar aplicação

```bash
uvicorn app.main:app --reload
```

A aplicação estará disponível em:

```text
http://127.0.0.1:8000
```

Documentação Swagger:

```text
http://127.0.0.1:8000/docs
```

---

# Banco de Dados

A aplicação utiliza SQLite para persistência local.

Arquivo criado automaticamente:

```text
mundo_invest.db
```

As tabelas são criadas automaticamente ao iniciar a aplicação.

---

# Endpoint 1 - Criar Cliente

## POST /clientes

### Exemplo de Requisição

```bash
curl -X POST "http://127.0.0.1:8000/clientes" \
-H "Content-Type: application/json" \
-d '{
  "cliente_nome": "João Silva",
  "cliente_email": "joao.silva@example.com",
  "tipo_solicitacao": "Atualização cadastral",
  "valor_patrimonio": 250000
}'
```

### Exemplo de Resposta

```json
{
  "id": 1,
  "nome": "João Silva",
  "email": "joao.silva@example.com",
  "tipo_solicitacao": "Atualização cadastral",
  "valor_patrimonio": 250000,
  "status": "Aguardando Análise",
  "prioridade": null
}
```

---

# Endpoint 2 - Webhook Pipefy

## POST /webhooks/pipefy/card-updated

### Exemplo de Requisição

```bash
curl -X POST "http://127.0.0.1:8000/webhooks/pipefy/card-updated" \
-H "Content-Type: application/json" \
-d '{
  "event_id": "evt_123",
  "card_id": "card_456",
  "cliente_email": "joao.silva@example.com",
  "timestamp": "2026-05-18T12:00:00Z"
}'
```

### Exemplo de Resposta

```json
{
  "message": "Webhook processado com sucesso",
  "event_id": "evt_123",
  "cliente_email": "joao.silva@example.com",
  "prioridade": "prioridade_alta",
  "status": "Processado"
}
```

---

# Regra de Negócio

A prioridade do cliente é definida conforme o patrimônio informado:

| Patrimônio | Prioridade |
|------------|------------|
| >= 200.000 | prioridade_alta |
| < 200.000 | prioridade_normal |

Após o processamento do webhook:

- Status → Processado
- Prioridade → Calculada automaticamente

---

# Integração Pipefy

A aplicação não realiza chamadas reais ao Pipefy.

Entretanto, foram implementadas as estruturas GraphQL baseadas na documentação oficial para:

## Criação de Card

```graphql
mutation CreateCard(...)
```

## Atualização de Campos

```graphql
mutation UpdateCardField(...)
```

As mutations ficam centralizadas em:

```text
app/services/pipefy_service.py
```

---

# Idempotência

Para evitar processamentos duplicados de webhooks:

- Cada evento possui um `event_id`
- Antes de processar um webhook, o sistema verifica se esse identificador já foi registrado
- Caso já exista, o evento é rejeitado

---

# Executando os Testes

Rodar todos os testes:

```bash
pytest -v
```

Resultado esperado:

```text
9 passed
```

---

# Cobertura dos Testes

Os testes automatizados cobrem:

### Clientes

- Criação de cliente com sucesso
- Validação de e-mail inválido
- Validação de campos obrigatórios
- Validação de patrimônio negativo
- Bloqueio de e-mail duplicado

# Testes Automatizados

Os testes ficam isolados na pasta raiz `tests/`, separando completamente o código de produção do código de teste.

```text
tests/
├── conftest.py
├── test_clientes.py
└── test_webhooks.py
```

### Webhooks

- Processamento de prioridade alta
- Processamento de prioridade normal
- Bloqueio de event_id duplicado
- Cliente não encontrado

---

# Visão de Produção (AWS)

Uma possível arquitetura para produção seria:

### API

- API Gateway
- AWS Lambda

### Persistência

- Amazon RDS PostgreSQL

### Processamento de Eventos

- Amazon SQS
- AWS Lambda

### Logs e Monitoramento

- Amazon CloudWatch

Fluxo:

```text
Cliente
   ↓
API Gateway
   ↓
Lambda
   ↓
RDS PostgreSQL
   ↓
Webhook Pipefy
   ↓
SQS
   ↓
Lambda de Processamento
   ↓
Atualização do Cliente
```

Essa arquitetura permite escalabilidade horizontal, processamento assíncrono de webhooks e alta disponibilidade.

---

# Autor

Paulo Cesar