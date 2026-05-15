def validar_lote(row):
    problemas = []
    labels = []

    temperatura = float(row["temperatura"])
    perda = float(row["perda_kg"])
    quantidade = float(row["quantidade_produzida"])

    if temperatura > 30:
        problemas.append("Temperatura acima do limite")
        labels.append("HIGH_TEMPERATURE")

    if perda > 50:
        problemas.append("Perda acima do limite")
        labels.append("HIGH_LOSS")

    if quantidade < 900:
        problemas.append("Produção abaixo do esperado")
        labels.append("LOW_PRODUCTION")

    if temperatura > 35 or perda > 80:
        labels.append("CRITICAL")

    prioridade = "Alta" if "CRITICAL" in labels else "Média"

    return {
        "problemas": problemas,
        "labels": labels,
        "prioridade": prioridade
    }