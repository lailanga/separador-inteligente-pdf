def montar_nome(template, dados):
    nome = template

    for chave, valor in dados.items():
        nome = nome.replace(f"{{{chave}}}", valor)

    return nome