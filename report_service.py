import pandas as pd

def gerar_relatorio(inconsistencias):
    df = pd.DataFrame(inconsistencias)

    df.to_excel(
        "saida/inconsistencias.xlsx",
        index=False
    )

    print("Relatório gerado")