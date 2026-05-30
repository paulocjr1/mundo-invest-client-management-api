import logging

logger = logging.getLogger(__name__)


CREATE_CARD_MUTATION = """
mutation CreateCard($pipeId: ID!, $title: String!, $fields: [FieldValueInput!]) {
  createCard(input: {
    pipe_id: $pipeId,
    title: $title,
    fields_attributes: $fields
  }) {
    card {
      id
    }
  }
}
"""


UPDATE_CARD_FIELD_MUTATION = """
mutation UpdateCardField(
  $cardId: ID!,
  $fieldId: String!,
  $newValue: String!
) {
  updateCardField(input: {
    card_id: $cardId,
    field_id: $fieldId,
    new_value: $newValue
  }) {
    card {
      id
    }
  }
}
"""


class PipefyService:

    def criar_card(
        self,
        nome: str,
        email: str,
        valor_patrimonio: int,
        tipo_solicitacao: str,
    ) -> str:

        payload = {
            "query": CREATE_CARD_MUTATION,
            "variables": {
                "pipeId": "123456",
                "title": nome,
                "fields": [
                    {"field_id": "email", "field_value": email},
                    {
                        "field_id": "valor_patrimonio",
                        "field_value": str(valor_patrimonio),
                    },
                    {
                        "field_id": "tipo_solicitacao",
                        "field_value": tipo_solicitacao,
                    },
                ],
            },
        }

        logger.info("Payload CreateCard: %s", payload)

        # Simulação
        return "card_simulado_001"

    def atualizar_card(
        self,
        card_id: str,
        status: str,
        prioridade: str,
    ) -> bool:

        payload_status = {
            "query": UPDATE_CARD_FIELD_MUTATION,
            "variables": {
                "cardId": card_id,
                "fieldId": "status",
                "newValue": status,
            },
        }

        payload_prioridade = {
            "query": UPDATE_CARD_FIELD_MUTATION,
            "variables": {
                "cardId": card_id,
                "fieldId": "prioridade",
                "newValue": prioridade,
            },
        }

        logger.info("Payload Update Status: %s", payload_status)
        logger.info("Payload Update Prioridade: %s", payload_prioridade)

        # Simulação
        return True