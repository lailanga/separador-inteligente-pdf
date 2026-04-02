import re

PADROES = {
    "empenho": r"Número do Empenho:\s*(\d+)",
    "liquidacao": r"Número da Liquidação:\s*(\d+)",
    "comprovante": r"Número do Comprovante:\s*(\d+)",
}

def extrair_dados(texto, campos_ativos):
    dados = {}

    for campo in campos_ativos:
        padrao = PADROES.get(campo)
        if padrao:
            match = re.search(padrao, texto)
            dados[campo] = match.group(1) if match else "NA"

    return dados