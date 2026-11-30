
"""
MOTOR DO MAIOR PREFIXO (maximal munch)  -  RESPONSÁVEL: INTEGRANTE 3 - Daniela

Lê UM lexema a partir de uma posição da linha, rodando o AFD.
Quem chama este módulo é o analisador.py (Integrante 4), que cuida de
espaços, repetição até o fim da linha e erros.
"""

from afd import INICIAL, ERRO, delta, eh_final, categoria


def emitir_token(categoria_token, lexema, caminho):
    """Monta a tupla do token. Formato combinado com o grupo:
    (categoria, lexema, caminho)  -> caminho = lista de estados."""
    return (categoria_token, lexema, caminho)


def ler_lexema(linha, inicio):
    """
    Implementação da regra do maior prefixo (RF03).

    Entrada:
      linha  : string da linha inteira
      inicio : índice (a partir de 0) do primeiro caractere do lexema.
               Garantia do analisador: linha[inicio] NÃO é espaço.

    Retorno: tupla do token OU None (nenhum prefixo válido: erro léxico).

    NÃO trata espaços nem erros: isso é do analisador.py.
    """

    estado = INICIAL
    caminho = [estado]

    ultimo_final = None
    fim = inicio
    caminho_final = []

    i = inicio

    # Percorre a entrada aplicando as transições do AFD
    while i < len(linha):
        proximo = delta(estado, linha[i])

        if proximo == ERRO:
            break

        estado = proximo
        caminho.append(estado)
        i += 1

        # Guarda o último estado final alcançado
        if eh_final(estado):
            ultimo_final = estado
            fim = i
            caminho_final = caminho.copy()

    # Nenhum prefixo válido encontrado
    if ultimo_final is None:
        return None

    # Reconhece o maior prefixo válido
    lexema = linha[inicio:fim]

    return emitir_token(
        categoria(ultimo_final),
        lexema,
        caminho_final
    )
