import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("PIPEFY_TOKEN")
PIPE_ID = os.getenv("PIPEFY_PIPE_ID")

LABELS_MAP = {
    "CRITICAL": os.getenv("LABEL_CRITICAL"),
    "HIGH_TEMPERATURE": os.getenv("LABEL_HIGH_TEMPERATURE"),
    "HIGH_LOSS": os.getenv("LABEL_HIGH_LOSS"),
    "LOW_PRODUCTION": os.getenv("LABEL_LOW_PRODUCTION"),
}


def montar_label_ids(labels):
    ids = []

    for label in labels:
        label_id = LABELS_MAP.get(label)

        if label_id:
            ids.append(label_id)

    return list(set(ids))


def criar_card_pipefy(row, resultado_validacao):
    problemas = resultado_validacao["problemas"]
    prioridade = resultado_validacao["prioridade"]
    label_ids = montar_label_ids(resultado_validacao["labels"])

    url = "https://api.pipefy.com/graphql"

    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }

    mutation = """
    mutation CreateCard($input: CreateCardInput!) {
      createCard(input: $input) {
        card {
          id
          title
        }
      }
    }
    """

    descricao = (
        f"Foi identificada uma não conformidade no lote {row['lote']}.\n\n"
        f"Data: {row['data']}\n"
        f"Produto: {row['produto']}\n"
        f"Linha: {row['linha']}\n"
        f"Temperatura registrada: {row['temperatura']}°C\n"
        f"Quantidade produzida: {row['quantidade_produzida']}\n"
        f"Perda registrada: {row['perda_kg']} kg\n"
        f"Operador: {row['operador']}\n"
        f"Turno: {row['turno']}\n\n"
        f"Problemas identificados: {' | '.join(problemas)}"
    )

    variables = {
        "input": {
            "pipe_id": int(PIPE_ID),
            "title": (
            f"NC {prioridade} | "
            f"{row['data']} | "
            f"Lote {row['lote']} | "
            f"{row['produto']}"
            ),
            "label_ids": label_ids,
            "fields_attributes": [
                {"field_id": "lote_1", "field_value": str(row["lote"])},
                {"field_id": "produto_1", "field_value": str(row["produto"])},
                {"field_id": "temperatura_1", "field_value": str(row["temperatura"])},
                {"field_id": "perda_kg_1", "field_value": str(row["perda_kg"])},
                {"field_id": "problemas", "field_value": " | ".join(problemas)},
                {"field_id": "linha", "field_value": str(row["linha"])},
                {"field_id": "quantidade_produzida", "field_value": str(row["quantidade_produzida"])},
                {"field_id": "operador", "field_value": str(row["operador"])},
                {"field_id": "turno", "field_value": str(row["turno"])},
                {"field_id": "data_ocorrencia", "field_value": str(row["data"])},
                {"field_id": "prioridade", "field_value": prioridade},
                {"field_id": "descricao", "field_value": descricao},
            ]
        }
    }

    response = requests.post(
        url,
        json={"query": mutation, "variables": variables},
        headers=headers
    )

    data = response.json()

    if response.status_code != 200 or "errors" in data:
        print("Erro ao criar card:")
        print(data)
        return None

    print("Card criado com sucesso:")
    print(data)

    return data