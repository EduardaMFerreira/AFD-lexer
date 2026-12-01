"""
SAÍDA FORMATADA  -  RESPONSÁVEL: INTEGRANTE 4

Transforma tokens, caminhos e erros em texto para o usuário.
"""

SETA = " → "


def formatar_caminho(caminho):
    """["q0","q_s","q_se","q_id"] -> "q0 → q_s → q_se → q_id" (RF05)"""
    texto = ""
    for k in range(len(caminho)):
        if k > 0:
            texto += SETA
        texto += caminho[k]
    return texto


def formatar_token(token):
    """(categoria, lexema, caminho) -> 'CATEGORIA(lexema)'."""
    categoria, lexema, _caminho = token
    return categoria + "(" + lexema + ")"


def formatar_resumo(tokens):
    """Só os tokens, separados por espaço: 'ID(x) OP(=) NUM(3)'."""
    return " ".join([formatar_token(t) for t in tokens])


def mensagem_erro(caractere, posicao):
    """'_' no início de token usa a mesma mensagem (nunca 'fora do alfabeto')."""
    return "erro léxico: caractere '" + caractere + "' na posição " + str(posicao)


def reportar_erro(tokens_validos, caractere, posicao):
    """RF07: tokens válidos até o erro + mensagem do erro."""
    mensagem = mensagem_erro(caractere, posicao)
    if len(tokens_validos) == 0:
        return mensagem
    return formatar_resumo(tokens_validos) + SETA + mensagem


def formatar_linha_resumo(tokens, erro):
    """Só a linha do enunciado, sem caminhos. É o que os testes comparam."""
    if erro is not None:
        return reportar_erro(tokens, erro[0], erro[1])
    if len(tokens) == 0:
        return "(nenhum token)"
    return formatar_resumo(tokens)


def formatar_saida(tokens, erro):
    """Linha 1: resumo do enunciado. Depois, uma linha de caminho por token."""
    linhas = [formatar_linha_resumo(tokens, erro)]
    for token in tokens:
        linhas.append("  " + formatar_token(token) + ": " + formatar_caminho(token[2]))
    return "\n".join(linhas)