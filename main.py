import logging
import pandas as pd
import shutil
from pathlib import Path

from validator import validar_lote
from pipefy_service import criar_card_pipefy
from report_service import gerar_relatorio

logging.basicConfig(
    filename="logs/automacao.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def mover_para_processados(caminho_csv):
    pasta_processados = Path("processados")

    pasta_processados.mkdir(exist_ok=True)

    arquivo = Path(caminho_csv)

    destino = pasta_processados / arquivo.name

    shutil.move(str(arquivo), str(destino))

    logging.info(f"Arquivo movido para: {destino}")

    print(f"Arquivo movido para: {destino}")


def main(caminho_csv):
    logging.info("Iniciando automação de qualidade")

    df = pd.read_csv(caminho_csv)

    df.columns = df.columns.str.strip()

    logging.info(f"Arquivo carregado com {len(df)} registros")

    inconsistencias = []

    for _, row in df.iterrows():
        resultado = validar_lote(row)

        if resultado["problemas"]:

            logging.warning(
                f"Não conformidade encontrada | "
                f"Data: {row['data']} | "
                f"Lote: {row['lote']} | "
                f"Produto: {row['produto']} | "
                f"Problemas: {' | '.join(resultado['problemas'])}"
            )

            criar_card_pipefy(row, resultado)

            inconsistencias.append({
                "data": row["data"],
                "lote": row["lote"],
                "produto": row["produto"],
                "linha": row["linha"],
                "problemas": " | ".join(resultado["problemas"]),
                "prioridade": resultado["prioridade"]
            })

        else:
            logging.info(
                f"Lote aprovado | "
                f"Data: {row['data']} | "
                f"Lote: {row['lote']} | "
                f"Produto: {row['produto']}"
            )

    gerar_relatorio(inconsistencias)

    mover_para_processados(caminho_csv)

    logging.info(
        f"Automação finalizada | "
        f"Inconsistências encontradas: {len(inconsistencias)}"
    )


if __name__ == "__main__":
    main()