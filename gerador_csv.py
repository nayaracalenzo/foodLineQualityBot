import pandas as pd
from datetime import datetime
from pathlib import Path

def gerar_csv_producao():
    Path("entrada").mkdir(exist_ok=True)

    data_hoje = datetime.now().strftime("%Y-%m-%d")

    dados = [
        {
            "data": data_hoje,
            "lote": "L001",
            "produto": "Biscoito Recheado",
            "linha": "Linha 1",
            "temperatura": 28,
            "quantidade_produzida": 1200,
            "perda_kg": 12,
            "operador": "Carlos",
            "turno": "Manhã"
        },
        {
            "data": data_hoje,
            "lote": "L002",
            "produto": "Macarrao Instantaneo",
            "linha": "Linha 2",
            "temperatura": 36,
            "quantidade_produzida": 800,
            "perda_kg": 80,
            "operador": "Ana",
            "turno": "Tarde"
        }
    ]

    df = pd.DataFrame(dados)

    caminho = f"entrada/producao_{data_hoje}.csv"
    df.to_csv(caminho, index=False, encoding="utf-8")

    print(f"CSV gerado automaticamente: {caminho}")

    return caminho